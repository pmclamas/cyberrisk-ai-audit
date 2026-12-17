"""Check the S01 documentation example only. No IAM service or product engine."""

import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import unittest


DOCS = Path(__file__).resolve().parents[2] / "docs" / "requirements"
EXAMPLE = DOCS / "examples" / "s01-mfa.json"
SCOPE = ("asset", "account", "policy", "control_id", "test_id")


def fingerprint(snapshot):
    data = json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def observation(record, scope):
    """Apply the proposed truth table to one synthetic snapshot."""
    if record is None:
        return "not_run"
    source = record.get("snapshot")
    if not isinstance(source, dict) or fingerprint(source) != record.get("sha256"):
        return "error"
    if any(source.get(field) != scope[field] for field in SCOPE):
        return "error"
    value = source.get("mfa_enforced")
    if value is None:
        return "not_run"
    if not isinstance(value, bool):
        return "error"
    return "pass" if value else "fail"


def check_closure(example):
    """Reject an unsupported closure claim in this particular worked example."""
    try:
        check_trace(example)
    except KeyError as exc:
        raise ValueError(f"Missing field: {exc.args[0]}") from exc


def check_trace(example):
    scope = example["context"]
    finding, risk = example["finding"], example["risk"]
    action, report = example["treatment"], example["report"]
    if scope["simulation_flag"] is not True or report["simulation_flag"] is not True:
        raise ValueError("Missing simulation notice")
    for name, result in (("initial", "fail"), ("retest", "pass")):
        record = example[name]
        if record is not None:
            for field in ("snapshot", "sha256"):
                if field not in record:
                    raise ValueError(f"Missing field: {name}.{field}")
        if observation(record, scope) != result or record["expected_check"] != result:
            raise ValueError(f"Unsupported {name} result")

    first, last = (example[name]["snapshot"] for name in ("initial", "retest"))
    for field in ("audit_run_id", "evidence_id"):
        if not first[field] or not last[field] or first[field] == last[field]:
            raise ValueError("Reused or missing identifier")
    links = (
        (finding["control_id"], scope["control_id"]),
        (finding["evidence_id"], first["evidence_id"]),
        (risk["finding"], finding["id"]),
        (action["risk"], risk["id"]),
        (last.get("retest_of"), action["id"]),
        (report["finding"], finding["id"]),
        (report["action"], action["id"]),
        (report["retest_evidence"], last["evidence_id"]),
    )
    if any(not target or ref != target for ref, target in links):
        raise ValueError("Broken trace")

    times = (first["collected_at"], action["changed_at"], last["collected_at"], report["reviewed_at"])
    start, change, retest, review = (datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ") for t in times)
    if not start < change < retest < review:
        raise ValueError("Invalid timeline")
    if (
        finding["review"] != "confirmed"
        or not isinstance(action["owner"], str)
        or not action["owner"].strip()
        or action["decision"] != "mitigate"
        or not action["due"]
        or report["reviewer"] != "Simulated internal auditor"
        or report["decision"] != "close action"
    ):
        raise ValueError("Missing treatment or review")
    if report["requirement_assessment"] != "not_assessed" or report["risk_reassessment"] != "pending":
        raise ValueError("Unsupported conclusion")


class WalkthroughTests(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.scope = self.example["context"]
        self.retest = self.example["retest"]

    def test_documented_source_points_exist(self):
        text = (DOCS / "s01-early-validation.md").read_text(encoding="utf-8")
        refs = set(re.findall(r"`([A-Z0-9-]+/[a-z0-9-]+)`", text))
        with (DOCS / "coverage-inventory.csv").open(encoding="utf-8", newline="") as stream:
            inventory = {row["point_id"] for row in csv.DictReader(stream)}
        self.assertTrue({"SCN-S01/mfa", "AC-08/evidence", "AC-10/retest-s01"} <= refs)
        self.assertEqual(refs - inventory, set())

    def test_worked_trace(self):
        check_closure(self.example)
        self.assertEqual(self.scope["account"], "MHG-ADM-01")
        self.assertEqual(self.scope["asset"], "MHG-EHR-LAB")
        self.assertEqual(self.scope["policy"], "LAB-MFA-v1")
        for name, run, evidence in [("initial", "R1", "E1"), ("alternative", "R0", "E0"),
                                    ("retest", "R2", "E2")]:
            source = self.example[name]["snapshot"]
            self.assertEqual((source["audit_run_id"], source["evidence_id"]), (run, evidence))
        self.assertEqual(self.example["treatment"]["due"], "2026-12-03")
        self.assertEqual(set(self.example["risk"]["impacts"]),
                         {"confidentiality", "integrity", "continuity"})
        self.assertIs(self.example["initial"]["snapshot"]["mfa_enforced"], False)
        self.assertIs(self.retest["snapshot"]["mfa_enforced"], True)

    def test_only_confirmed_false_supports_the_initial_finding(self):
        for value, expected in [(None, "not_run"), (0, "error"), ("false", "error"), (True, "pass")]:
            with self.subTest(value=value):
                before = self.example["initial"]
                source = dict(before["snapshot"], mfa_enforced=value)
                changed = dict(before, snapshot=source, sha256=fingerprint(source))
                self.assertEqual(observation(changed, self.scope), expected)
                with self.assertRaisesRegex(ValueError, "Unsupported initial"):
                    check_closure(dict(self.example, initial=changed))

    def test_alternative_is_a_gap_without_a_control_finding(self):
        alternative = self.example["alternative"]
        self.assertNotIn("mfa_enforced", alternative["snapshot"])
        self.assertEqual(observation(alternative, self.scope), "not_run")
        self.assertEqual(alternative["expected_check"], "not_run")
        self.example["initial"] = alternative
        self.example["finding"]["evidence_id"] = alternative["snapshot"]["evidence_id"]
        with self.assertRaisesRegex(ValueError, "Unsupported initial"):
            check_closure(self.example)

    def test_missing_artifact_never_supports_closure(self):
        self.assertEqual(observation(None, self.scope), "not_run")
        self.example["retest"] = None
        with self.assertRaisesRegex(ValueError, "Unsupported retest"):
            check_closure(self.example)

    def assert_retest_rejected(self, changes, expected=None, reason="Unsupported retest"):
        # Recompute the digest so a semantic error cannot hide behind an integrity failure.
        snapshot = {**self.retest["snapshot"], **changes}
        variant = dict(self.retest, snapshot=snapshot, sha256=fingerprint(snapshot))
        if expected is not None:
            self.assertEqual(observation(variant, self.scope), expected)
        with self.assertRaisesRegex(ValueError, reason):
            check_closure(dict(self.example, retest=variant))

    def test_failed_unknown_and_malformed_retests(self):
        for value, expected in [(False, "fail"), (None, "not_run"), (0, "error"), (1, "error"),
                                ("false", "error"), ("true", "error"), ([], "error")]:
            with self.subTest(value=value):
                self.assert_retest_rejected({"mfa_enforced": value}, expected)
        self.retest["snapshot"].pop("mfa_enforced")
        self.assert_retest_rejected({}, "not_run")

    def test_wrong_scope(self):
        for field in SCOPE:
            with self.subTest(field=field):
                self.assert_retest_rejected({field: "different"}, "error")

    def test_replay_and_stale_evidence(self):
        for field in ("audit_run_id", "evidence_id"):
            value = self.example["initial"]["snapshot"][field]
            self.assert_retest_rejected({field: value}, reason="Reused")
        for time in ("09:59", "10:00", "11:31"):
            self.assert_retest_rejected({"collected_at": f"2026-12-01T{time}:00Z"},
                                        reason="Invalid timeline")

    def test_missing_fields_explain_why_closure_is_blocked(self):
        for name, field in [("report", "reviewer"), ("finding", "evidence_id"),
                            ("retest", "snapshot"), ("retest", "sha256"), ("treatment", "due")]:
            with self.subTest(name=name, field=field):
                changed = self.example[name].copy()
                del changed[field]
                with self.assertRaisesRegex(ValueError, "Missing field: .*" + field):
                    check_closure({**self.example, name: changed})

    def test_bad_digest(self):
        self.retest["sha256"] = "0" * 64
        self.assertEqual(observation(self.retest, self.scope), "error")
        with self.assertRaisesRegex(ValueError, "Unsupported retest"):
            check_closure(self.example)

    def test_dangling_links(self):
        self.assert_retest_rejected({"retest_of": "A0"}, reason="Broken trace")
        for name, field in [("finding", "evidence_id"), ("finding", "control_id"), ("risk", "finding"),
                            ("treatment", "risk"), ("report", "finding"), ("report", "action"),
                            ("report", "retest_evidence")]:
            with self.subTest(name=name, field=field):
                changed = {**self.example[name], field: "unrelated"}
                with self.assertRaisesRegex(ValueError, "Broken trace"):
                    check_closure({**self.example, name: changed})

    def test_no_automatic_closure_or_compliance(self):
        for name, field, value in [("finding", "review", "pending"), ("treatment", "owner", ""),
                                   ("report", "reviewer", ""), ("report", "decision", "pending"),
                                   ("report", "simulation_flag", False),
                                   ("report", "requirement_assessment", "compliant"),
                                   ("report", "risk_reassessment", "reduced")]:
            with self.subTest(field=field):
                changed = {**self.example[name], field: value}
                with self.assertRaises(ValueError):
                    check_closure({**self.example, name: changed})


if __name__ == "__main__":
    unittest.main()
