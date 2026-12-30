# Step 1.3 — Requirements Traceability Matrix final documentary review

**Document:** REQ-RTM-001 closure-review supplement · **Date:** 2026-12-30 · **Owner:** Pedro Lamas  
**State:** WP04 CANDIDATE — FINAL DOCUMENTARY OWNER REVIEW PENDING; Step 1.3 OPEN.  
**Input baseline:** protected main `01141ad679a2f6f258f85cc2b6b86fd635d714d7` (live main re-read). PR #30 merged at that commit; Issue #29 CLOSED/completed. Step 1.2 Final Owner Acceptance was approved on 2026-12-29. No GitHub writes in WP04.

## 1. Authority and work-package reconciliation

The Owner approved the Step 1.3 relational trace model, four work packages, deliverables and AC-S1.3-01–08. On 2026-12-30 the Owner accepted all four review points at each checkpoint: WP01 data contract/baseline/N01–05/limitations; WP02 matrix and relations/validation/F01–03/limitations; WP03 forward lifecycle contract/S01 pilot/F01–03/limitations. WP04 was authorised by the last decision. These are documentary checkpoint approvals, not product approval or a substitute for final Step closure. The reviewed integration candidate consolidates [REQ-RTM-001](requirements-traceability-matrix-specification.md) v0.2 (candidate) and the approved WP03 lifecycle contract. Paths below are proposed, subject to Owner approval.

## 2. Final quality evidence

| Check | Result at review |
|---|---|
| Input identity | 42/42 local input SHA-256, Git blob identity and byte size match approved manifest; supplementary fixture digest/blob/size match separately verified receipt. Scope is selected input replay, not full checkout. |
| Approved requirements | 198/198 exact row hashes: 122 FR, 13 NFR, 19 SEC, 22 DAT, 22 CON; 196 Must and 2 Should. |
| Source coverage | 403/403 eligible Full points; 1,147 associations = 677 eligible Full + 458 Partial + 12 trace-only Pending; no current documentary gap; LINKS_COMPLETE. |
| Verification design | 327 exact criteria/excerpt offsets, 964 NOT_TESTED case designs, 992 exact relations. |
| Supplemental RTM | 198-row / 42-column matrix; 7,219 unique 14-column edges, 11 types; 920 explicit dependencies, no orphan/self-edge/cycle; 24 decision groups OPEN; 11 conditional options unselected and 2 Should protocols pending. |
| Output verification | 17/17 WP02 checks and 10/10 supplemental WP04 checks. Separate code paths, same approved inputs; computational review only, not independent human approval. |
| Reproduction | Eight derived CSVs independently rebuilt in a new temporary directory from the accepted construction procedures and compared byte-for-byte; 8/8 matches, original bytes retained. First attempt at pilot replay lacked the manifest in the temporary output; copying the unchanged, verified manifest resolved the setup issue; successful full candidate rerun included it explicitly. |
| Adverse mutation validation | 25/25 isolated documentary challenges rejected by the expected semantic detector (16 detected by WP02, nine additionally detected by the supplemental checker). The tests intentionally mutate temporary copies; approved artifacts unchanged. |
| Existing auxiliary tests | 36/36 passed; approved coverage projection LINKS_COMPLETE. No product tests. |
| S01 pilot | 45 context occurrences, 33 distinct requirements, 10 groups, 58 criteria, 160 case designs, 170 canonical edges; 22 points, 73 associations (39 Full, 34 Partial); six points with Full links exclusively outside selected context; 17 sample-only links, 10 worked case-design edges; three sample snapshot digests. |
| Future artefacts | All seven fields unavailable for each of 198 requirements: 1,386 markers, zero future lifecycle edges, zero product verification executions or product acceptance. |

Approved matrix SHA-256 `4ba26c0e23b41ed0a96a79355edfdd1bdce36d8e9be6a7ade3e747b6da173f49`; relations `a59ca46ae8ad115651854297b74868afca5ceabce02092262c52665712eee367`; approved manifest `816fa406124c111acaed02785cc73b4d4ced48b286a3c98ff28bdf48390a2173`. All remain byte-identical. Full trace data lives in the canonical sources, not duplicated in the supplemental relations. The 507 retained scope qualifications are not 507 gaps. Three accepted source-versus-explicit-scope distinctions and six continuous obligations remain as written.

## 3. WP04 findings and proposed resolution

| Finding | Evidence and consequence | Proposed disposition |
|---|---|---|
| S13-QR-01 — Valid but unrelated provenance / unsupported governance qualifier | Mutations N12 and N25 escaped the WP02-only checks, which verified existence or status but not every exact origin/authority qualifier. Original 7,219 edges pass edge-bound provenance and 54 exact governance references. | Require both validators; the new checker verifies exact paired source paths/keys/fields and authority dispositions. No accepted RTM data change. |
| S13-QR-02 — Execution and scope-ledger assurance | N14 and N15 escaped WP02-only output checks: unsupported canonical case execution and corrupted scope ledger count. The original 964 cases remain NOT_TESTED; 198 ledger rows reconcile. | Require supplemental execution and ledger checks; do not treat WP02 alone as sufficient. |
| S13-QR-03 — Pilot-specific assurance | N19–23 target mis-scoped expansion, illegal source credit, false case execution, branch confusion and promotion of sample to product evidence. WP02 checker predates these outputs; no pilot coverage was implied. | Run supplemental pilot checks with original source tables and sample; retain explicit noncredit/NOT_TESTED classification and scope limitations. |
| S13-QR-04 — Handover and reproducibility scope | Historical PROJECT_STATE.md at PR #30 records Step 1.2 preparation and does not reflect later final acceptance/Step 1.3 entry. WP02 and WP03 construction tooling was private; successful reproduction is useful only if exact procedures are available. | Reconcile PROJECT_STATE.md in proposed change set; publish five standard-library auxiliary scripts for deterministic generation, complementary checks and temporary adverse mutation tests, subject to separate Owner authorisation. No product dependency or CI/workflow change. |

These are validation/tooling and procedural findings, not new product requirement gaps. Corrective checks performed in the candidate and original approved data unchanged. The 25 challenge outcomes and assertion diagnostics are in [negative-mutation-results.csv](traceability/evidence/negative-mutation-results.csv). A detector accepting a challenge outside its own coverage is not a pass and is why the compound procedure requires both checkers. All tests use assertions; optimisation is rejected. No claim that all latent defects are excluded.

## 4. Reproduce (standard library only)

Run from an authorised local repository checkout where the final candidate scripts and exported files are available; the pinned baseline must be accessible. The command creates temporary directories and reads Git history, never mutates protected main. Do not run with Python optimisation. On candidate review before GitHub integration, use a verified pinned replay as BASE and the candidate paths as OUT/SCRIPTS instead.

```sh
set -eu
BASE_SHA=01141ad679a2f6f258f85cc2b6b86fd635d714d7
BASE=$(mktemp -d)
REBUILD=$(mktemp -d)
OUT="$PWD/docs/requirements/traceability"
SCRIPTS="$PWD/scripts/validation/rtm"
git archive "$BASE_SHA" | tar -xf - -C "$BASE"
python3 -B "$SCRIPTS/build_rtm.py" "$BASE" "$OUT/rtm-baseline-manifest.json" "$REBUILD"
cp "$OUT/rtm-baseline-manifest.json" "$REBUILD/"
python3 -B "$SCRIPTS/build_pilot.py" "$BASE" "$REBUILD" "$REBUILD"
for f in requirements-traceability-matrix.csv requirements-traceability-relations.csv \
  evidence/scope-normalisation-ledger.csv evidence/scope-residual-register.csv \
  s01-pilot-context-trace.csv s01-pilot-source-trace.csv \
  s01-pilot-fixture-trace.csv s01-pilot-worked-case-designs.csv
do
  cmp "$OUT/$f" "$REBUILD/$f"
done
python3 -B "$SCRIPTS/validate_rtm.py" "$BASE" "$OUT"
python3 -B "$SCRIPTS/verify_final.py" "$BASE" "$OUT" "$OUT"
python3 -B "$SCRIPTS/test_negative_mutations.py" "$BASE" "$OUT" "$OUT" \
  "$SCRIPTS/validate_rtm.py" "$SCRIPTS/verify_final.py" "$REBUILD/negative-mutation-results.csv"
(cd "$BASE" && python3 -B -m unittest discover -s scripts/validation -p 'test_*.py' -v)
# Temporary directories BASE and REBUILD may be removed by the engineer after reviewing results.
```

The mutation suite copies only the 42 manifest inputs, supplementary synthetic fixture and selected exports, individually for each test. The tests deliberately bypass the immutable manifest hash barrier to challenge semantics; the production documentary reconstruction separately checks exact input hashes. Use the existing approved checker procedure in [requirements-quality-review-report.md](requirements-quality-review-report.md) for LINKS_COMPLETE. The exact diagnostic wording may vary by Python version; challenge IDs and verdicts must reconcile.

## 5. Acceptance criteria and limitations

The following labels are concise descriptions of the Owner-approved AC-S1.3-01–08, not replacement criteria.

| Criterion | Evidence / state |
|---|---|
| AC-S1.3-01 | Pinned manifest identity and authorised current revisions; supported. |
| AC-S1.3-02 | 403 points / 1,147 qualified source edges exact and coverage checked; supported. |
| AC-S1.3-03 | 198 exact approved requirements and bidirectional source/approval joins; supported. |
| AC-S1.3-04 | 327 / 964 / 992 verified canonical design joins; supported. |
| AC-S1.3-05 | Exact typed scope, phase, dependency, decision and historical bridges; supported with accepted qualifiers/decisions. |
| AC-S1.3-06 | Truthful future artefact status and exact documentary S01 pilot; supported, WP03 accepted. |
| AC-S1.3-07 | Structural checks, deterministic reproduction and 25 adverse mutations supported. Independent human Owner review pending; no claim of independent human approval. |
| AC-S1.3-08 | OPEN: authorised publication/PR, separate merge authorisation, post-merge exact path/blob and functional documentary reproduction, PMO reconciliation and Final Owner Acceptance required. |

Carry forward Phase 0 environment findings ENV-F001–003, deferred repository/environment/Codex assurance, formal workspace/editor ADRs, AI-002 D-006, regulatory applicability and source revalidation in Phase 2, all 24 open groups, 11 unselected Phase 2 choices, two Should protocol decisions, continuous qualifier gaps in numerical target ranges, S01 selection and five previously known helper scope limitations. Only synthetic data; no external legal/source revalidation, application implementation, stack selection, product verification, M01, release-gate or Step 1.4 acceptance.

## 6. Proposed integration

Candidate scope: one modified handover file; 18 additions (specification, this review, eight derived exports including ledgers and S01 views, pinned manifest, fixture receipt, mutation review CSV, five auxiliary standard-library scripts). No source catalogue, source mapping, PRS, release gate, security settings, workflow, application or dependency change. Use `docs/step-1.3-rtm` only if Owner approves the exact change set and explicitly authorises GitHub Issue, branch, commits and PR. Review proposed PR diff against the path/byte manifest; request separate squash-and-merge authorisation after exact head verification. Verify post-merge exact paths/blobs and reproduce validation on merged outputs against the original pinned input baseline, reconcile governance and obtain Final Owner Acceptance before closing Issue/Step or entering Step 1.4. No publication or merge yet.
