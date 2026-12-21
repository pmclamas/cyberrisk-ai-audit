"""Synthetic fixtures only. No PRS records or Owner decisions are created."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import check_requirements_coverage as check


def encode(data):
    return json.dumps(data).encode("utf-8")


def synthetic(groups):
    catalog, links = [], []
    for number, point in enumerate(sorted(set().union(*groups.values())), 1):
        key = f"FR-{number:03}"
        catalog.append({
            "requirement_id": key, "version": "fixture-v1", "status": "Approved",
            "source": f"synthetic/{point}", "statement": f"Fixture for {point}",
            "acceptance_criteria": f"Observe synthetic output {number}",
            "verification_method": "Inspection+Test", "target_phase": "Phase 1",
            "review_record": f"synthetic-approval/{key}",
        })
        links.append({
            "point_id": point, "requirement_id": key,
            "extent": "Full", "review_ref": f"synthetic-review/{point}",
        })
    return catalog, {"charter_sha256": check.CHARTER_SHA256,
                     "inventory_sha256": check.INVENTORY_SHA256,
                     "requirements_sha256": check.digest(encode(catalog)),
                     "links": links, "gaps": []}


class CoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.groups = check.inventory()

    def setUp(self):
        self.catalog, self.review = synthetic(self.groups)
        self.links = self.review["links"]
        self.pdf = next(row for row in self.links if row["point_id"] == "AC-14/pdf")
        self.req = next(row for row in self.catalog if row["requirement_id"] == self.pdf["requirement_id"])

    def run_review(self):
        data = encode(self.catalog)
        self.review["requirements_sha256"] = check.digest(data)
        result = check.assess(self.groups, data, encode(self.review))
        with contextlib.redirect_stdout(io.StringIO()) as output:
            code = check.report(self.groups, result)
        return code, output.getvalue()

    def omit(self, points):
        keys = {row["requirement_id"] for row in self.links if row["point_id"] in points}
        self.links[:] = [row for row in self.links if row["point_id"] not in points]
        self.catalog[:] = [row for row in self.catalog if row["requirement_id"] not in keys]

    def test_inventory_views(self):
        sizes = {"AC": 78, "DEL": 52, "MOD": 41, "CAP": 39, "SCN": 62, "RULE": 131}
        for family, count in sizes.items():
            self.assertEqual(sum(len(v) for k, v in self.groups.items() if k.startswith(family + "-")), count)
        self.assertEqual(self.groups["AC-14"], {"AC-14/" + name for name in
                         "fastapi streamlit sqlite csv pdf json notice".split()})

    def test_synthetic_complete(self):
        code, output = self.run_review()
        self.assertEqual(code, 0)
        self.assertIn("LINKS_COMPLETE", output)
        self.assertNotIn("PASS", output)

    def test_all_gate_ids_but_missing_pdf(self):
        self.omit({"AC-14/pdf"})
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("AC groups referenced 16/16, complete 15/16", output)
        self.assertIn("AC-14 6/7", output)
        self.assertIn("UNMAPPED AC-14/pdf", output)
        self.assertNotIn("UNLINKED_REQUIREMENT", output)

    def test_fastapi_alone(self):
        self.omit(self.groups["AC-14"] - {"AC-14/fastapi"})
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("AC groups referenced 16/16, complete 15/16", output)
        self.assertIn("AC-14 1/7", output)
        self.assertIn("UNMAPPED AC-14/notice", output)

    def test_full_gates_do_not_cover_other_deliverables(self):
        self.omit({"DEL-GRC/third-party", "DEL-FIN/assumptions", "DEL-GRC/soa"})
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("AC groups referenced 16/16, complete 16/16", output)
        self.assertIn("DEL groups referenced 4/4, complete 2/4", output)
        self.assertIn("UNMAPPED DEL-GRC/third-party", output)

    def test_third_party_boundary_is_independent_of_gate_links(self):
        point = "SCN-S02/third-party-boundary"
        self.assertIn(point, self.groups["SCN-S02"])
        self.omit({point})
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("AC groups referenced 16/16, complete 16/16", output)
        self.assertIn("SCN groups referenced 3/3, complete 2/3", output)
        self.assertIn("UNMAPPED " + point, output)

    def test_each_single_omission_blocks_completion(self):
        # Remove both records so no orphan or stale digest can explain the failure.
        for point in sorted(set().union(*self.groups.values())):
            with self.subTest(point=point):
                self.catalog, self.review = synthetic(self.groups)
                self.links = self.review["links"]
                self.omit({point})
                code, output = self.run_review()
                self.assertEqual(code, 1)
                self.assertIn(f"UNMAPPED {point}\n", output)
                self.assertNotIn("UNLINKED_REQUIREMENT", output)

    def test_gap_overrides_even_a_full_link(self):
        gap = {"point_id": "AC-14/pdf", "owner": "Fixture", "reason": "Missing format",
               "close_when": "Review export criteria"}
        self.review["gaps"].append(gap)
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("OPEN_GAP AC-14/pdf", output)
        self.assertIn("points planned 77/78, approved links 77/78", output)
        self.review["gaps"].append(gap)
        with self.assertRaises(ValueError):
            self.run_review()

    def test_pending_or_partial_never_counts(self):
        for extent, ref in [("Pending", "x"), ("Partial", "x"), ("Full", "Pending")]:
            with self.subTest(extent=extent, ref=ref):
                self.pdf.update(extent=extent, review_ref=ref)
                code, output = self.run_review()
                self.assertEqual(code, 1)
                state = "PARTIAL" if extent == "Partial" else "PENDING_REVIEW"
                self.assertIn(f"{state} AC-14/pdf", output)

    def test_multiple_partial_links_cannot_hide_missing_full_link(self):
        self.pdf["extent"] = "Partial"
        self.links.append(dict(self.pdf, requirement_id=self.links[0]["requirement_id"]))
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("PARTIAL AC-14/pdf", output)
        self.assertIn("AC-14 6/7", output)

    def test_proposal_separate_from_approval(self):
        self.req.update(status="Proposed", review_record="Pending")
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("points planned 78/78, approved links 77/78", output)
        self.assertIn("PROPOSED_ONLY AC-14/pdf", output)

    def test_inactive_never_counts(self):
        for status in check.INACTIVE:
            self.req["status"] = status
            code, output = self.run_review()
            self.assertEqual(code, 1)
            self.assertIn("points planned 77/78, approved links 77/78", output)
            self.assertIn("INACTIVE_ONLY AC-14/pdf", output)

    def test_later_state_still_needs_approval(self):
        for status in check.APPROVED:
            self.req.update(status=status, review_record="Pending")
            with self.assertRaises(ValueError):
                self.run_review()

    def test_many_to_many_counts_a_point_once(self):
        self.links.append(dict(self.pdf, requirement_id=self.links[0]["requirement_id"]))
        code, output = self.run_review()
        self.assertEqual(code, 0)
        self.assertIn("points planned 78/78, approved links 78/78", output)

    def test_duplicate_pair_and_duplicate_record(self):
        for rows in [self.links, self.catalog]:
            rows.append(rows[0].copy())
            with self.assertRaises(ValueError):
                self.run_review()
            rows.pop()

    def test_orphan_requirement_blocks_otherwise_complete_review(self):
        self.catalog.append(dict(self.req, requirement_id="SEC-999"))
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("UNLINKED_REQUIREMENT SEC-999", output)

    def test_wrong_namespace_and_unknown_targets(self):
        for key in ["UCF-001", "AC-14", "AC-S1.2-05", "M01", "FR-999"]:
            self.pdf["requirement_id"] = key
            with self.assertRaises(ValueError):
                self.run_review()
        self.pdf["requirement_id"] = self.req["requirement_id"]
        for point in ["AC-14", "AC-17/pdf", "M01", "MOD-M08/assets"]:
            self.pdf["point_id"] = point
            with self.assertRaises(ValueError):
                self.run_review()

    def test_bad_metadata(self):
        for key, value in [("requirement_id", "UCF-100"), ("acceptance_criteria", " "),
                           ("version", None), ("source", "TBD"), ("status", "PASS"),
                           ("verification_method", "Maybe"), ("target_phase", True)]:
            with self.subTest(key=key):
                original = self.req[key]
                self.req[key] = value
                with self.assertRaises(ValueError):
                    self.run_review()
                self.req[key] = original

    def test_stale_exports(self):
        for field in ("requirements_sha256", "inventory_sha256", "charter_sha256"):
            with self.assertRaises(ValueError):
                check.assess(self.groups, encode(self.catalog), encode(dict(self.review, **{field: "old"})))

    def test_modified_source_or_denominator(self):
        with tempfile.TemporaryDirectory() as folder:
            changed = Path(folder) / "changed"
            changed.write_bytes(check.CHARTER.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "Charter changed"):
                check.inventory(charter=changed)
            original = check.INVENTORY.read_bytes()
            for data in [original.replace(b"Export PDF", b"Optional PDF"),
                         b"".join(row for row in original.splitlines(True) if b"AC-14/pdf" not in row)]:
                changed.write_bytes(data)
                with self.assertRaisesRegex(ValueError, "Inventory changed"):
                    check.inventory(source=changed)

    def test_empty_exports_cannot_pass(self):
        self.catalog.clear()
        self.links.clear()
        code, output = self.run_review()
        self.assertEqual(code, 1)
        self.assertIn("AC groups referenced 0/16, complete 0/16", output)

    def test_unknown_or_incomplete_gap(self):
        gap = {"point_id": "AC-17/foo", "owner": "Fixture", "reason": "Missing",
               "close_when": "Review export criteria"}
        self.review["gaps"].append(gap)
        with self.assertRaises(ValueError):
            self.run_review()
        gap.update(point_id="AC-14/pdf", owner="TBD")
        with self.assertRaises(ValueError):
            self.run_review()

    def test_inventory_only_has_no_coverage_claim(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(check.main(["--inventory-only"]), 0)
        self.assertIn("NOT_ASSESSED", output.getvalue())
        self.assertNotIn("LINKS_COMPLETE", output.getvalue())

    def test_cli_and_invalid_json(self):
        with tempfile.TemporaryDirectory() as folder:
            req = Path(folder) / "requirements.json"
            review = Path(folder) / "review.json"
            args = ["--requirements", str(req), "--review", str(review)]
            req.write_bytes(encode(self.catalog))
            review.write_bytes(encode(self.review))
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(check.main(args), 0)
                self.pdf["extent"] = "Partial"
                review.write_bytes(encode(self.review))
                self.assertEqual(check.main(args), 1)
                for bad in [b"{", b'{"a":1,"a":2}', b"[]", b"\xff",
                            encode(dict(self.review, links={})), encode(dict(self.review, extra=0))]:
                    review.write_bytes(bad)
                    self.assertEqual(check.main(args), 2)


if __name__ == "__main__":
    unittest.main()
