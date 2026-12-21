# Reviewing requirements coverage

**Coverage procedure for REQ-PLAN-001 v1.1** · Owner approved and integrated on 2026-12-14 · [Finding 02](https://github.com/pmclamas/cyberrisk-ai-audit/issues/15) · [PR #16](https://github.com/pmclamas/cyberrisk-ai-audit/pull/16) · [4f0ca60](https://github.com/pmclamas/cyberrisk-ai-audit/commit/4f0ca604a81de4770c7e5d7f33ff7d0cacc1c26b)

**WP-01 amendment draft · 2026-12-21.** The Owner approved the AC-04 interpretation and SM-002–006 dispositions in the Intermediate Owner Review. The exact inventory change and documentary integration remain subject to separate review and authorisation. See the [source mapping review](source-mapping-review.md).

A gate can be referenced while one of its obligations has no requirement. A deliverable can disappear even when every gate has a link. Use this review to locate omissions during PRS derivation and again when reconciling the RTM. **Actual PRS coverage is unassessed.** The checks currently use synthetic records.

## 1. Establish what must be traced

Review the [inventory](coverage-inventory.csv) against [GOV-CHARTER-001 v2.1](../governance/master-project-charter.md) before considering the proposed mappings. Each row has a stable local `point_id`, a Charter `section` and a short `review_point`. The part before `/` identifies the group within the section. The Charter controls meaning, including every qualifier. These keys identify source occurrences and do not allocate product requirement IDs.

| View | Charter | Groups | Points | Review focus |
|---|---|---:|---:|---|
| `AC` | §11 | 16 | 78 | Every part of each numbered release criterion |
| `DEL` | §10 | 4 | 52 | Deliverables and their components, including items outside numbered gates |
| `MOD` | §3 | 7 | 41 | Responsibilities of M01–M07 |
| `CAP` | §3 | 7 | 39 | Shared capabilities |
| `SCN` | §4 | 3 | 62 | Inputs, boundaries and outputs of S01–S03 |
| `RULE` | §§1–2, 5–9, 11 | 10 | 131 | Cross-cutting constraints, context, qualifiers and exclusions |

A single requirement may support several views. For example, PDF export appears in both M06 and AC-14. Review each occurrence against its own source. Never sum views into a product coverage percentage. The 52 deliverable points can be satisfied by combined artefacts where the Charter groups them. They do not prescribe 52 documents.

- Preserve quantities, units, relationships and populations. AI subsets count inside their totals. AC-04 concerns UCF requirements or outcomes and requirement–control relationships. Counting PRS records or engineering links cannot establish AC-04. The Owner confirmed on 2026-12-21 that “100” means a minimum of 100 distinct valid UCF requirement/outcome–control pairs in the evaluated baseline. Duplicate records and historical versions of the same logical pair do not increase the count. Retain source and version evidence; later data and methodology design must establish the detailed validity and identity rules.
- Keep the §4 third-party assessment limited and transversal to S02 and S03; no fourth deep scenario. Screen AI-001 and AI-003 only. Keep AI-002 workflow design D-006 pending; workflow-level assessment is still required without assuming approval of the inherited two-workflow proposal. Interpret S03 evaluation within the synthetic administrative boundary and exclude clinical execution. Candidate checks, technologies and schema entities remain options. AC-14 keeps its named references unless change control approves a substitution.
- Distinguish source conditions from product choices. Trace exclusions to constraints, historical source references to revalidation obligations and later decisions to their planned review. Use §§12–14 and the Roadmap for authority and timing. Review approved decisions and additional sources separately under [the plan](requirements-engineering-plan.md). The inventory covers Charter product scope only.

### AC-04 counting decision — Owner approved 2026-12-21

The source wording in Charter §11 is unchanged. The Intermediate Owner Review establishes a minimum of 100 distinct valid logical UCF requirement/outcome–control pairs in the evaluated baseline. A pair refers to the same requirement/outcome identity and control identity regardless of repeated or historical versions; retain source and version provenance and history separately. The physical identity representation, version-resolution policy and detailed mapping-validity rules remain design/methodology work. These examples assume valid source and version data except where explicitly noted.

| Input | Expected count outcome |
|---|---|
| 99 distinct valid pairs | Below threshold |
| 100 distinct valid pairs | Meets count |
| 101 distinct valid pairs | Meets count |
| 99 distinct valid pairs plus one duplicate | Below threshold |
| 99 distinct valid pairs plus a historical version of one pair | Below threshold |
| 99 distinct valid pairs plus an invalid relationship | Below threshold |
| 100 distinct valid pairs plus duplicate or historical records | Meets count; count remains 100 |

These are documentary acceptance examples for the future product, not executed product tests. No row establishes overall AC-04 satisfaction: the requirements/outcomes and AI subset targets and source/version evidence also apply. The previous exactly-100 alternative is not the selected interpretation. See the [source mapping review](source-mapping-review.md) for the dated decision and inventory diff.

## 2. Review individual links

1. Reconcile all source clauses in both directions. Check for omissions, reduced thresholds, lost exclusions and accidental additions. If a point contains several conditions, verify **all** of them. Split a point under review if independent checks are needed. Agree the inventory revision before evaluating a PRS extract.
2. Compare the extract with the full, versioned PRS. For each point read the linked statement and observable acceptance criteria, check the verification method and record the precise revision and review evidence. Record `Full` only when the link accounts for the complete point. For example, `AC-14/notice` requires the simulation notice for CSV, PDF **and** JSON. A missing format makes that link partial. Multiple partial links cannot silently become full. Refine the decomposition if necessary.
3. For each group, divide distinct eligible points by **all expected points** in that group. A group is referenced if any link exists and complete only when all points have eligible approved links. One full link is enough for its point. Additional full links never increase its weight. An open gap vetoes credit, even alongside a full link. Log omissions and partial coverage with reason, owner and closure condition. Preserve unresolved decisions and exceptions for disposition.
4. Review the planned column before the Owner decision. It includes fully reviewed proposals and approved revisions. Recheck approved links after the decision. Verify every approval reference against the exact revision. Record the inventory and PRS revisions, reviewer, date, findings and dispositions. Repeat after any change. An orphan active record in the extract blocks completion.
5. Keep implementation, test execution, control effectiveness, legal applicability and release decisions separate. The checker cannot establish semantic adequacy, authenticity of review records, completeness of the supplied PRS extract or satisfaction of AC-01–AC-16.

## 3. Reproduce the checks

Use Python 3 and the standard library from the repository root. This is read-only documentation tooling. It selects no product runtime.

```sh
python3 -B scripts/validation/check_requirements_coverage.py --inventory-only
python3 -B -m unittest discover -s scripts/validation -p 'test_*.py' -v
```

Inventory mode checks the pinned SHA-256 digests of the Charter and inventory, lists group sizes and prints `NOT_ASSESSED`. Its zero exit code applies only to inventory integrity. The tests generate temporary synthetic records. They exercise the following cases, including removal of both the mapping and its target so that orphan checks cannot mask a missing source obligation.

| Synthetic change | Gate IDs present | Gates with full links | Independent result |
|---|---:|---:|---|
| Omit PDF in AC-14 | 16/16 | 15/16 | AC-14 has 6/7 points |
| Retain only FastAPI in AC-14 | 16/16 | 15/16 | AC-14 has 1/7 points |
| Remove the third-party assessment, illustrative SoA and Financial Assumptions Register | 16/16 | 16/16 | Two §10 groups remain incomplete |
| Remove the fourth-scenario exclusion | 16/16 | 16/16 | S02 group remains incomplete |
| Remove each point separately | Varies | Varies | Every omission must block completion |

### Future review inputs

Use two separate UTF-8 JSON files exported for review. These are projections of the records in plan §5 and the future trace links. They do not define a storage schema or replace the PRS and RTM.

```sh
python3 -B scripts/validation/check_requirements_coverage.py --requirements requirements.json --review review.json
```

**Requirements export** is an array of records in scope for the Charter review. Use the complete applicable set, including any unlinked records. Each record has exactly the following string fields.

| Fields | Values |
|---|---|
| `requirement_id`, `version` | Unique FR, NFR, SEC, DAT or CON identifier per plan §4 and its controlled revision |
| `source`, `statement`, `acceptance_criteria` | Authoritative reference, obligation and observable conditions |
| `verification_method`, `target_phase` | Plan §5 method and `Phase 1` through `Phase 10`. Join multiple values with `+` without padding, e.g. `Inspection+Test` |
| `status`, `review_record` | Plan §4 status and the Owner record covering that revision. Use `Pending` when approval is outstanding. Approved, Implemented, Tested and Validated require the record. Deferred, Superseded and Rejected receive no credit. |

**Review export** is an object containing exactly these five fields.

| Field | Value |
|---|---|
| `charter_sha256` | Exact lowercase Charter digest printed by inventory mode |
| `inventory_sha256` | Exact lowercase inventory digest printed by inventory mode |
| `requirements_sha256` | SHA-256 of the exact requirements export bytes, recorded at review time |
| `links` | Array of unique `point_id` and `requirement_id` pairs, each also containing `extent` (`Full`, `Partial` or `Pending`) and `review_ref` pointing to the dated mapping review. A pending review receives no credit. |
| `gaps` | Array of open gaps, one entry per affected `point_id`, with `reason`, `owner` and `close_when`. Consolidate open reasons for the same point. Use an empty array when none is open. |

Use non-empty, trimmed strings for record fields. Preserve exact identifiers. A bare gate or milestone cannot be a point. Use a single review record for multiple links only when its scope lists them explicitly. Pin the exports to the reviewed revision. Changing a digest without checking the underlying changes invalidates the review.

| Review exit | Meaning |
|---|---|
| `0` · `LINKS_COMPLETE` | All expected points have eligible approved links in the submitted data and there are no active orphans. Human review remains necessary. |
| `1` · `LINKS_INCOMPLETE` | Inspect unmapped points, partial or pending links, proposals, open gaps and unlinked records. |
| `2` | Invalid arguments, unreadable or malformed input, unknown references, duplicates or stale digests. Correct the input before interpreting coverage. |

For each point without an eligible approved link, the report shows one state in this order. An `OPEN_GAP` overrides all links. Then `PROPOSED_ONLY` indicates full planned coverage, `PARTIAL` a reviewed but incomplete link, `PENDING_REVIEW` a link awaiting review, `INACTIVE_ONLY` a link only to excluded records and `UNMAPPED` no link. Inspect the underlying records for concurrent causes.

The [validator](../../scripts/validation/check_requirements_coverage.py) pins both source files independently of any mapping export. A hash detects changed bytes, including editorial edits. It cannot certify the original decomposition. On a source change, compare revisions, retain stable keys, document splits and retirements, review the inventory diff with the Owner, then refresh the pins and [regression tests](../../scripts/validation/test_requirements_coverage.py) in the same controlled change. Reassess affected mappings. Never regenerate the denominator from observed links.
