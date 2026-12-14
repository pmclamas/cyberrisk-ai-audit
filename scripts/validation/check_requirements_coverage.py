"""Check documentary links against a frozen Charter inventory, without product claims."""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
CHARTER = ROOT / "docs/governance/master-project-charter.md"
INVENTORY = ROOT / "docs/requirements/coverage-inventory.csv"
CHARTER_SHA256 = "d3b2c3d3be639c61b63f097405a591ae29f80dce09e2e36f9f60f2daf85f2307"
INVENTORY_SHA256 = "af8700e1007172cf25291fe189e3f30c696d264be4a5e59b2cc80d364f26e3a3"
APPROVED = {"Approved", "Implemented", "Tested", "Validated"}
INACTIVE = {"Deferred", "Superseded", "Rejected"}
METHODS = {"Test", "Inspection", "Analysis", "Demonstration"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(charter=CHARTER, source=INVENTORY):
    data = source.read_bytes()
    if digest(charter.read_bytes()) != CHARTER_SHA256:
        raise ValueError("Charter changed. Reconcile the inventory before review.")
    if digest(data) != INVENTORY_SHA256:
        raise ValueError("Inventory changed. Review the denominator before use.")
    rows = csv.DictReader(io.StringIO(data.decode("utf-8")), strict=True)
    if rows.fieldnames != ["point_id", "section", "review_point"]:
        raise ValueError("Invalid inventory columns")
    groups = {}
    for row in rows:
        point = row["point_id"]
        group, _, name = point.partition("/")
        members = groups.setdefault(group, set())
        if not name or point in members or not row["review_point"].strip():
            raise ValueError(f"Invalid or duplicate inventory point {point}")
        members.add(point)
    if {g for g in groups if g.startswith("AC-")} != {f"AC-{i:02}" for i in range(1, 17)}:
        raise ValueError("Expected AC-01 through AC-16")
    return groups


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def fields(record, names, context):
    if not isinstance(record, dict) or set(record) != set(names.split()):
        raise ValueError(f"{context} requires exactly these fields: {names}")


def records(items, names, context):
    if not isinstance(items, list):
        raise ValueError(f"{context} must be an array")
    for number, item in enumerate(items, 1):
        where = f"{context}[{number}]"
        fields(item, names, where)
        for key, value in item.items():
            if not isinstance(value, str) or not value.strip() or value != value.strip():
                raise ValueError(f"{where}.{key} must be a non-empty, trimmed string")
        yield item


def pending(value):
    return value.casefold() in {"pending", "not yet available", "tbd", "unknown", "none", "n/a", "-"}


def requirements(data):
    catalog = {}
    names = ("requirement_id version status source statement acceptance_criteria "
             "verification_method target_phase review_record")
    for row in records(data, names, "requirements"):
        key, status = row["requirement_id"], row["status"]
        if not re.fullmatch(r"(FR|NFR|SEC|DAT|CON)-[0-9]{3,}", key) or key in catalog:
            raise ValueError(f"Invalid or duplicate requirement {key}")
        if status not in APPROVED | INACTIVE | {"Proposed"}:
            raise ValueError(f"Unknown status for {key}")
        if any(pending(row[name]) for name in ("source", "statement", "acceptance_criteria", "version")):
            raise ValueError(f"Incomplete requirement {key}")
        if not set(row["verification_method"].split("+")).issubset(METHODS):
            raise ValueError(f"Unknown method for {key}")
        phases = row["target_phase"].split("+")
        if not all(re.fullmatch(r"Phase ([1-9]|10)", phase) for phase in phases):
            raise ValueError(f"Unknown target phase for {key}")
        if status in APPROVED and pending(row["review_record"]):
            raise ValueError(f"Missing approval record for {key}")
        catalog[key] = status
    return catalog


def assess(groups, catalog_bytes, review_bytes):
    """Count unique points with at least one full, reviewed link to an eligible record."""
    review = json.loads(review_bytes.decode("utf-8"), object_pairs_hook=unique_keys)
    fields(review, "charter_sha256 inventory_sha256 requirements_sha256 links gaps", "review")
    if review["charter_sha256"] != CHARTER_SHA256:
        raise ValueError("Review references another Charter revision")
    if review["inventory_sha256"] != INVENTORY_SHA256:
        raise ValueError("Review references another inventory")
    if review["requirements_sha256"] != digest(catalog_bytes):
        raise ValueError("Review references another requirements revision")
    catalog = requirements(json.loads(catalog_bytes.decode("utf-8"), object_pairs_hook=unique_keys))
    expected = set().union(*groups.values())
    gaps = set()
    for gap in records(review["gaps"], "point_id reason owner close_when", "gaps"):
        point = gap["point_id"]
        if point not in expected or point in gaps:
            raise ValueError(f"Unknown or duplicate gap for {point}")
        if any(pending(gap[name]) for name in ("reason", "owner", "close_when")):
            raise ValueError(f"Incomplete gap for {point}")
        gaps.add(point)

    pairs, referenced, planned, approved = set(), set(), set(), set()
    partial, awaiting = set(), set()
    for link in records(review["links"], "point_id requirement_id extent review_ref", "links"):
        point, key = link["point_id"], link["requirement_id"]
        if point not in expected or key not in catalog or (point, key) in pairs:
            raise ValueError(f"Unknown or duplicate link {point} -> {key}")
        if link["extent"] not in {"Full", "Partial", "Pending"}:
            raise ValueError(f"Unknown extent for {point}")
        pairs.add((point, key))
        referenced.add(point)
        if point in gaps or catalog[key] in INACTIVE:
            continue
        if link["extent"] == "Pending" or pending(link["review_ref"]):
            awaiting.add(point)
            continue
        if link["extent"] == "Partial":
            partial.add(point)
            continue
        planned.add(point)
        if catalog[key] in APPROVED:
            approved.add(point)

    active = {key for key, status in catalog.items() if status not in INACTIVE}
    orphans = active - {key for _, key in pairs}
    return referenced, planned, approved, gaps, orphans, partial, awaiting


def report(groups, result):
    referenced, planned, approved, gaps, orphans, partial, awaiting = result
    for family in dict.fromkeys(group.partition("-")[0] for group in groups):
        members = {g: pts for g, pts in groups.items() if g.startswith(family + "-")}
        present = sum(bool(pts & referenced) for pts in members.values())
        complete = sum(pts <= approved for pts in members.values())
        points = set().union(*members.values())
        print(f"{family} groups referenced {present}/{len(members)}, complete {complete}/{len(members)}"
              f" | points planned {len(points & planned)}/{len(points)},"
              f" approved links {len(points & approved)}/{len(points)}")
        for group, subset in members.items():
            if subset <= approved:
                continue
            print(f"  {group} {len(subset & approved)}/{len(subset)} approved links")
            for point in sorted(subset - approved):
                if point in gaps:
                    state = "OPEN_GAP"
                elif point in planned:
                    state = "PROPOSED_ONLY"
                elif point in partial:
                    state = "PARTIAL"
                elif point in awaiting:
                    state = "PENDING_REVIEW"
                elif point in referenced:
                    state = "INACTIVE_ONLY"
                else:
                    state = "UNMAPPED"
                print(f"    {state} {point}")
    for key in sorted(orphans):
        print(f"UNLINKED_REQUIREMENT {key}")
    complete = not orphans and all(pts <= approved for pts in groups.values())
    print("LINKS_COMPLETE" if complete else "LINKS_INCOMPLETE")
    print("Structural check only. Verify meaning and review records independently.")
    return 0 if complete else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory-only", action="store_true")
    parser.add_argument("--requirements", type=Path)
    parser.add_argument("--review", type=Path)
    args = parser.parse_args(argv)
    if args.inventory_only:
        if args.requirements or args.review:
            parser.error("--inventory-only cannot be combined with exports")
    elif not (args.requirements and args.review):
        parser.error("supply --inventory-only or both --requirements and --review")
    try:
        groups = inventory()
        if args.inventory_only:
            print(f"Charter SHA-256 {CHARTER_SHA256}")
            print(f"Inventory SHA-256 {INVENTORY_SHA256}")
            for group, points in groups.items():
                print(group, len(points))
            print("NOT_ASSESSED (inventory only)")
            return 0
        return report(groups, assess(groups, args.requirements.read_bytes(), args.review.read_bytes()))
    except (OSError, ValueError, csv.Error, RecursionError) as exc:
        print(f"INVALID_INPUT {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
