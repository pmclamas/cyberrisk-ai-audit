# REQ-RTM-001 — Requirements Traceability Matrix specification

**Revision:** 0.2 integration candidate (S1.3-WP04) · **Date:** 2026-12-30  
**Owner:** Pedro Lamas · **State:** CANDIDATE — FINAL DOCUMENTARY OWNER REVIEW PENDING  
**Baseline:** pmclamas/cyberrisk-ai-audit protected main `01141ad679a2f6f258f85cc2b6b86fd635d714d7`  
**Authority:** Charter v2.1; Roadmap v1.0; REQ-PLAN-001 v1.1 §8–10; REQ-PRS-001; WP05-DA-001; Step 1.2 Final Owner Acceptance; Step 1.3 Execution Plan Revision 1.0 Owner Acceptance (2026-12-30).

## 1. Purpose and boundaries

This is the data contract for the engineering RTM (documentary traceability), not the UCF regulatory mapping, physical data model, application code or evidence of product execution. One requirement revision may trace to many independent source points, scopes, decisions, design artefacts and verification cases, and vice versa. A 198-row human-readable projection is a derived view; canonical relations, not delimited display summaries, are the source of truth. No new semantic coverage review is implied; only changed, contradictory or unmatched links require targeted review. No implementation, final stack selection, regulatory applicability determination, M01 or release-gate acceptance.

WP01 pinned the exact inputs and verified joins; WP02 constructed the two derived CSVs; WP03 defined future lifecycle links and the S01 documentary pilot. The Owner accepted the four review points of each of WP01, WP02 and WP03 on 2026-12-30. WP04 completed the candidate quality review and prepares controlled integration; documentary acceptance, publication, merge, post-merge readback and final Step acceptance remain separate. This specification consolidates the accepted contracts with the proposed integration paths, not a new product schema. Neither this candidate nor its acceptance authorises publication automatically.

## 2. Source precedence and canonical keys

Canonical input paths below are relative to `docs/requirements/` unless stated. The proposed integrated derived exports, unchanged approved manifest and supplementary pilot views reside in [traceability/](traceability/); scope ledgers, fixture input receipt and mutation results reside in [traceability/evidence/](traceability/evidence/). These are derived documentary artefacts, not alternative authoritative sources. All identifiers and revision strings are opaque, case-sensitive strings; a suffix such as “candidate” does not override the accepted status for an exact row. Reject missing/duplicate keys, malformed rows, stale version joins or ambiguous resolution. Never infer approval from a file being present.

| Entity or relation | Canonical key | Authoritative source |
|---|---|---|
| Requirement revision | requirement_id + version | functional-requirements-catalogue.csv / non-functional-requirements-catalogue.csv |
| Documentary approval | requirement_id + version | wp05-final-owner-acceptance-register.csv; approved_row_sha256, approved_status, scope_of_approval, owner_acceptance_ref |
| Source point | point_id | coverage-inventory.csv |
| Point review | point_id | wp05-source-point-review.csv; current_documentary_gap, final_documentary_approved_coverage, final_approved_full_links |
| Point → requirement revision | point_id + requirement_id + candidate_version | wp05-source-association-review.csv; current candidate_extent, role, relation_type, review_ref, final_documentary_approved_coverage, final_owner_acceptance_ref |
| Trace-only specialisation | point_id + requirement_id + candidate_version | wp05-trace-only-retained.csv; authoritative noncoverage_relation and no credit |
| Criterion | requirement_id + requirement_version + criterion_id | requirements-verification-criterion-register.csv; exact half-open character offsets/excerpt into catalogue acceptance_criteria |
| Case design | case_id + case_version | requirements-verification-case-catalogue.csv; method, responsible_phase, decision_refs, design_disposition, execution_status |
| Criterion → case design | requirement_id + requirement_version + criterion_id + case_id + case_version | requirements-acceptance-verification-matrix.csv |
| Backward reconciliation | requirement_id + current_version | wp05-backward-reconciliation.csv; current source/criterion/case/decision lists, final_lifecycle_status, final_owner_acceptance_ref |
| Open decision group | id | wp05-open-decisions.csv; owner, target_or_closure, status, final_documentary_disposition |
| Conditional disposition | requirement_id + historical version | wp05-conditional-dispositions-retained.csv, with explicit version bridge below |
| Documentary veto / finding | point_id / finding ID | wp05-mandatory-gap-disposition-register.csv / wp05-finding-disposition-register.csv |
| Scope keys | typed ID | Charter §§3,4,10,11; Roadmap phase IDs; REQ-SRC-001 source-mapping-review.md CAP IDs |
| Prior governance decision | namespace + ID | Charter decision records, Roadmap, REQ-BASE-001, REQ-SRC-001 and environment-baseline.md as applicable |

Each canonical relation shall retain its original provenance and direction. Inverse lookup is a query over the same relation, not another stored reverse row. Neither the matrix nor the supplemental relation table duplicates the 1,147 source edges or 992 verification edges; these remain authoritative in the pinned source tables.

WP05 final-documentary fields supersede earlier checkpoint status wording only within the approval scope. Historical source-link tables and WP03/04 registers remain accessible for provenance, not additional current edges. WP05 approval rows preserve `integration_status=NOT_PUBLISHED` from the acceptance checkpoint; PR #28 and subsequent final Step acceptance/PR #30 provide verified later integration evidence, not a reason to edit that historical field. The integrated PROJECT_STATE.md and closure review record the preparation checkpoint; the dated Owner acceptance and verified GitHub state supersede only the procedural state. The manifest records 42 independently read-back input identities; not a full clone.

## 3. Derived summary view (WP02)

File `requirements-traceability-matrix.csv`: one row per exact approved requirement revision, deterministic sort by requirement_id then version; UTF-8, RFC 4180-compatible CSV, LF, header fixed; all strings quoted where needed by CSV rules. Column contract:

| Field(s) | Meaning / derivation |
|---|---|
| requirement_id, requirement_version, requirement_type, title, priority, requirement_status | exact catalogue values |
| approved_row_sha256, documentary_approval_ref, approval_date, scope_of_approval | exact approval row |
| authoritative_source_ref, source_point_count, full_source_count, partial_source_count, pending_source_count | source as written and exact distinct point edges; counts not gate/compliance credit |
| criterion_count, case_design_count, criterion_case_relation_count, planned_verification_methods | canonical criteria/cases/edges; count distinct case keys, method summary only |
| module_ids, scenario_ids, capability_ids, release_gate_ids, target_phase_ids, final_verification_phase_id, verification_phase_ids | deterministic display sets from typed relations; distinctions below |
| dependency_ids, decision_group_ids, conditional_disposition | summary of typed, versioned edges; conditional status explicitly retained |
| raw_scope_links, raw_dependencies, scope_qualification | exact original text or explicit noncredit/ambiguity qualification; never silently discard prose |
| design_ref, adr_ref, issue_ref, implementation_ref, verification_execution_ref, evidence_ref, product_owner_acceptance_ref | exact existing authorised artefact only when proven, otherwise `Not yet available` |
| execution_status, lifecycle_trace_status, baseline_commit | `NOT_TESTED` at entry; lifecycle trace status `PLANNED` or `PARTIAL` where later real references exist; pinned SHA |

Use semicolon-separated sorted identifiers for display of sets only; not a join input. Empty applicable sets use an empty cell with an explicit qualifier for none/indirect/shared/unresolved where appropriate. No fabricated artefact ID or placeholder edge; the literal unavailable marker is not a foreign key. Historical PR #18 and documentary PRs may be separate historical context, not application implementation or case execution.

## 4. Supplemental typed relation register (WP02/03)

File [requirements-traceability-relations.csv](traceability/requirements-traceability-relations.csv). Fixed fields: `from_type,from_id,from_version,relation_type,to_type,to_id,to_version,qualifier,relation_status,source_path,source_row_key,source_field,authority_ref,baseline_commit`. Logical identity: first eight fields (endpoint type/ID/version, relation type and qualifier). One relation carries stable provenance; if multiple legitimate sources support an identical edge, use a deterministic semicolon-delimited list of source locators, not duplicate edges; locators must remain auditable as paired path/key/field. In WP02, only relationships with deterministic endpoints are emitted. Source row keys use exact canonical keys; version absent only for a non-versioned entity in a pinned baseline. All dynamic lifecycle artefact IDs must be sufficiently scoped (repo + issue/PR number; exact commit SHA; design/ADR ID and version; test case and run ID; evidence ID and digest; dated Owner decision). Do not use the literal unavailable marker as an endpoint.

| relation_type | From → to | Rules |
|---|---|---|
| IN_MODULE | requirement revision → module | M01–M07 module namespace only |
| IN_SCENARIO | requirement revision → scenario | S01–S03, qualify explicit / conditional / shared where appropriate |
| USES_CAPABILITY | requirement revision → capability | CAP-AUDIT/EVIDENCE/EVALUATION/ASSISTANT/FINANCE/API/DASHBOARD; only exact or authorised unambiguous aliases |
| REFERENCES_GATE | requirement revision → release gate | AC-01–16; direct / related / conditional as written, no assertion of gate coverage |
| TARGET_PHASE | requirement revision → phase | PHASE-00–PHASE-10; inclusive ranges only when explicit; continuous qualifier retained |
| FINAL_VERIFICATION_PHASE | requirement revision → phase | PHASE-10 from explicit scope or accepted final verification rule |
| PLANNED_VERIFICATION_PHASE | case design → phase | exact responsible_phase; criterion linkage via canonical matrix |
| DEPENDS_ON_REQUIREMENT | requirement revision → requirement revision | resolve explicit ID against unique approved current baseline; contextual note retained; not automatically a runtime or scheduling dependency |
| SUBJECT_TO_DECISION_GROUP | requirement revision → decision group | exact current backward decision references; case-level decision via case catalogue, do not duplicate |
| REFERENCES_GOVERNANCE_DECISION | requirement revision → governance decision | exact namespace and source; never inferred closed; D-006 remains proposed/pending |
| CONDITIONAL_SELECTION | requirement revision → historical disposition | retain old locator and explicit prior/current bridge, not selected |
| DESIGNED_BY / TRACKED_BY / IMPLEMENTED_BY / EXECUTED_BY / PRODUCES_EVIDENCE / ACCEPTED_BY | appropriate exact lifecycle entities | Appendix A defines precise endpoint types/closure conditions; only real approved artefact, not placeholders or proof by association |

Initial relation_status values: `DOCUMENTARY_TRACED`, `PLANNED`, `CONDITIONAL_PENDING`, `REFERENCE_ONLY`. Future execution/acceptance labels require separately verified evidence and Owner decision, not inheritance from PRS approval. Qualifier distinguishes semantics; conflicting qualifiers require resolution, not silent de-duplication. No product dependency or database technology implied.

## 5. Normalisation and exception policy (Owner accepted 2026-12-30)

**N01 — labelled vs legacy prose scope (122 FR + 76 cross-cutting).** Labelled fields use the known ordered labels `modules:`, `scenarios:`, `capabilities:`, `gates:`, `target phases:`, `final verification:`; phase lists may themselves use semicolons, so parse field boundaries, not all semicolons globally. Legacy prose uses complete semicolon segments plus explicit tokens, ranges and scoped qualifiers. Expand finite inclusive ranges (e.g. M01–M07, S01–S03, AC-01–AC-13/AC-01–16, 06–09) against the authoritative dictionary only. Expand explicit “all modules/scenarios”; “shared” is cross-scope context, not proof of distinct scenario membership. “S02 and conditional S01” yields S02 explicit and S01 conditional; preserve raw text. “none (shared interface)”, “none direct”, “indirect via linked requirements” stay qualifiers, not invented IDs. For gate phrases “related” and “no additional AC-14 threshold”, retain related/noncredit semantics. Do not equate any REFERENCES_GATE edge to Full. Untyped phrases remain in scope_qualification pending targeted resolution if essential. Do not invent a CAP-REPORTING, CAP-UCF or CAP-AI.

Approved dictionary to apply if accepted: Automated Audit Engine/Audit Engine → CAP-AUDIT; Evidence & Findings Service/Evidence & Findings/Evidence → CAP-EVIDENCE where used as named capability; AI Security Evaluation/AI Evaluation → CAP-EVALUATION; AI Audit Assistant/Audit Assistant → CAP-ASSISTANT; Financial Risk Engine/Financial Engine → CAP-FINANCE; REST API/local API/API → CAP-API; Dashboard → CAP-DASHBOARD. Generic “AI”, “Reporting”, “UCF”, “shared/local platform”, “engineering deliverable” are context only unless separately explicit, and never broaden scope. Existing independently reviewed CAP and MOD source edges remain unchanged. WP02 enumerated the residual phrases and quantified the impact. Its F01–03 dispositions were accepted by the Owner; retain source/scope distinctions and the continuous qualifier as documented in the final review.

**N02 — phase distinctions.** Target delivery phases are not verification phase(s). Phase 10 final verification for all requirements is supported by accepted WP05 diagnostic and Roadmap; 14 scope rows omit an explicit “final 10” label but explicitly include phase 10. Derive FINAL_VERIFICATION_PHASE using documented final-verification rule provenance for those 14, without changing scope; never append Phase 10 to individual case responsible_phase if missing. Continuous with no explicit numeric range stays continuous context, not invented target phases; record the explicit final 10 and phase rule, and flag an absent numeric target for review if needed (WP02). Retain “continuous phases 01–10” as an explicit range with continuous qualifier.

**N03 — conditional version bridge.** 13 rows in wp05-conditional-dispositions-retained.csv: 11 Must options retain prior 0.2-candidate, current approved 0.3-wp05-e2-candidate; NFR-010/013 remain current 0.1. Join historical key to backward prior_review_version + current_version, then exact approval and `scope_of_approval=CONDITIONAL_PHASE2_CHECK_SELECTION_NOT_SELECTED` for eleven; never overwrite old field or count old versions as current. Keep eleven pending Phase 2 choices and two Should protocol-pending dispositions (A-P05), no implied selection and no artificial threshold. Any unmatched bridge blocks affected relation.

**N04 — dependencies and decisions.** Explicit requirement tokens in dependencies resolve to exact current baseline (920 directed distinct pairs observed, no self-edge or cycle); prose may reference Phase, decision, milestone, governance document, historical PR or source refs. Preserve as-written context; no inferred dependency from mere mentions in unrelated fields. Decision groups (A-Pxx…D-Pxx) are separate from D-001–007, DEC-001, RD-xxx, SM-002, WS-DEC-001 and VSC-DEC-001. Resolve governance references by exact authoritative occurrence; store governance status separate, including D-006 pending and ADRs still pending. All 24 groups are OPEN, and all current backward decision sets equal case-design decision union. Do not infer governance closure from the 24-group union.

**N05 — historical status and credit.** 327 criterion rows have historical CANDIDATE review_status; 198 exact approved row hashes and final WP05-DA-001 establish documentary requirement authority, not case execution. 35 historical veto rows record final retired disposition subject to conditions. The 12 Pending trace-only edges and 458 Partial edges remain no-credit; only 677 ELIGIBLE_FULL links count for distinct 403 points. A current gap overrides all Full links. An exception cannot remove an expected obligation without approved change control. PR #28/#30 and Issue #29 are documentary integration evidence; not product tests or gate validation.

## 6. Validation and maintenance

Rebuild from the exact pinned commit and manifest; verify input SHA-256 and Git blob identities; canonical approved row hash uses UTF-8 JSON with sorted keys, ensure_ascii=False and compact separators (no trailing line ending), matching existing approved procedure. Check unique and complete keys, exact versions, join endpoint sets, scope ID dictionaries and decision/group distinctions; reconcile independent point denominators and exact Full sets, not just totals; criterion excerpts must match half-open offsets; match case method, phase, decision, disposition, requirement scope/priority and reverse lists. Sort by logical key; reproducible ordering; retain raw qualifiers. Cross-check each summary count against canonical relations, current vs prior versions, no orphan keys or missing mandatory fields; validate inverse traversal and S01 sample. WP04 executed 25 isolated negative documentary mutations including duplicate, stale revision, orphan, Partial/Pending credited, current gap overridden, wrong namespace, conditional selection, false product PASS, corrupted counts/provenance and S01 boundaries. Use both the WP02 validator and independent supplemental checker; neither alone establishes all invariants. See [final review](step-1.3-closure-review.md). No runtime tests claimed here.

Maintain at each approved requirements revision or design/implementation change: version and update manifest, evaluate changed keys/impact, perform targeted semantic re-review for changed links, keep historical data, regenerate derived views and review diff, run checks, record decision and reconcile actual integration on protected main under authorised GitHub Flow. Owner handles significant changes and conflicts. Keep documentation-only verification, planned case, implemented/tested evidence and release acceptance separate. Use synthetic data only. No external framework licence/content revalidation in this Step.

## 7. Worked example (input reference only, not a WP02 export)

Inventory AC-01/processes → FR-002@0.2-candidate has an exact eligible Full documentary link and approved requirement row under WP05-DA-001. It contributes one independently expected process obligation, not gate AC-01 acceptance. FR-001@0.3-wp05-e1-candidate → AVC-FR-001-01 → AV-FR-001-01@0.1-design is a distinct verification-design chain; case responsible phases 04;09;10 and decisions C-P01/B-P02 remain planned/OPEN. Case execution is NOT_TESTED. The requirement's M01 is a module, never milestone M01. This illustrates that one source link, a case design and a product result have different evidentiary meanings.

## 8. Gate status and limitations

The three preparatory Work Packages were accepted with recorded limitations. AC-S1.3-01–06 have documentary support and 07 has candidate structural/reproducibility and adverse-mutation evidence; independent human Owner review remains required. AC-S1.3-08 is procedural and remains OPEN. Retain all prior decisions pending, including the 24 groups and 11 conditional options. No product lifecycle artefact reference may be materialised merely from the approval or integration of this specification.


## Appendix A — Forward lifecycle contract (WP03 accepted 2026-12-30; incorporated without new lifecycle edges)

### A.1 Scope and invariants

Maintain the approved 42-column matrix and 14-column relations; canonical source, criterion and case-design registers remain authoritative. WP02 output bytes remain unchanged. Seven future references per requirement remain `Not yet available` until exact authorised artefacts and their scope are verified. No placeholder relation, no inference from a PR, file existence, synthetic illustration, documentary approval, issue closure or planned phase. 198 requirement revisions remain NOT_TESTED and PLANNED. A document acceptance applies to the exact approved documentary revision, not product acceptance. Many-to-many relations are individual qualified edges; inverse queries use the same edges, not separately editable copies.

### A.2 Logical endpoint identities and evidence gates

Use typed, scoped, immutable identity; a version is mandatory for a versioned object. Existing 14-column relation format and provenance locator tuple apply. Exact endpoints and allowed directions follow; any other future type or status requires an approved contract revision.

| Relation | From type → to type | Exact key and minimum authority before materialising |
|---|---|---|
| DESIGNED_BY | requirement revision → design or adr | Design/ADR ID + revision, repository path and exact commit, explicit requirement scope, approval recorded; proposed/unapproved ADR not credit. An ADR may explain a trade-off without implementing a requirement. |
| TRACKED_BY | requirement revision or design → issue | Repository + issue number, exact authorised scope and verified issue record/state at observation; issue closure does not prove implementation. Documentary issue only qualifies as historical context, not a product work item. |
| IMPLEMENTED_BY | requirement revision or issue → implementation | Repo + exact integrated commit + path/component or immutable change-set identifier and explicit mapped scope; verify approved change, diff and integration, including relevant dependency changes. Partial implementation remains partial. An issue-level link cannot substitute for explicit requirement-level coverage. |
| EXECUTED_BY | case_design → test_run | Case ID/version + immutable run ID, tested commit/build, scoped protocol/oracle version, approved fixture/config revisions, run authority, timestamp and recorded execution result; actual product execution only. A case may have multiple runs or variants. Never convert a case design into a run merely because its expected result is known. |
| PRODUCES_EVIDENCE | test_run → evidence | Unique scoped evidence ID + revision/digest, source locator, observation/collection and ingestion timestamps where relevant, fixture, run identity, integrity verification and access controls. A recorded absence may be a gap record, not a fabricated payload digest; identify metadata and reason explicitly. No unsupported favourable result. |
| ACCEPTED_BY | requirement revision or test_run or evidence → owner_acceptance | Dated Authorised Owner decision ID + exact revision/scope, verified evidence references, applicable closure conditions and explicitly adjudicated exceptions; rejection/defer is not acceptance. Product-level authority is distinct from document/PR acceptance; a scoped run/evidence review does not itself accept the requirement. |

For a verified lifecycle link retain existing relation fields and a specific qualifier (e.g. partial design scope, approved integrated implementation scope, run variant, evidence role, acceptance scope). At this checkpoint only existing documentary status labels are in force; future execution/acceptance labels and field encodings remain to be authorised before use. Store the observation authority and immutable artefact locators as paired references. Links must resolve against registered endpoint records, with no dangling IDs or unsupported version transitions. Phase 1 proposes no physical schema, DB or runtime technology.

### A.3 Forward trace and inverse checks

1. Start at exact approved requirement revision, verify source point extent and decision restrictions, join canonical criterion and versioned case designs. Preserve shared/conditional/related qualifiers; neither Full documentary source mapping nor a planned case is product evidence.
2. Before design work or case execution, determine applicable open decisions and phase authority; resolve or explicitly defer under approved conditions, never silently select an option. An approved design or issue may provide planning trace without implementation.
3. Link verified implementation, then actual case-run records (including negative/boundary variants) to their scoped artefacts. Preserve historical versions; retest is a new run, not mutation of a prior result. Missing or invalid input yields the approved non-favourable disposition and recorded reason, not PASS; separate execution state, observed outcome, control implementation/effectiveness, requirement assessment and treatment disposition.
4. Review evidence integrity and provenance as separate assertions. Hash consistency alone cannot authenticate source or validate policy applicability. Access only synthetic fixtures and explicitly authorised labs.
5. For requirement-level acceptance prove every applicable approved criterion and required case/variant with current, comparable evidence; Must conditions cannot be bypassed by count aggregation or a skipped case. Non-applicable/deferred conditions require an explicit authorised disposition and traceable consequence, not a pass. Review outstanding findings, open decisions and limitations independently; one passing test never proves regulatory compliance or release gate acceptance.
6. Inverse traverse from acceptance to scoped evidence, run, case version, criterion, requirement version and canonical source point. For evidence without a valid run, or a run for a stale case/implementation version, block the affected acceptance and retain the history. From source to requirement, design, implementation, current run/evidence and acceptance verify each endpoint separately; an arrow missing at any stage is an explicit gap.

### A.4 Projection and transition control

Keep the seven reference fields as derived display projections only; never join using semicolon summary strings. `design_ref`/ `adr_ref` derive solely from verified DESIGNED_BY links of correct endpoint type; `issue_ref` from TRACKED_BY; `implementation_ref` from verified requirement-scoped IMPLEMENTED_BY; `verification_execution_ref` from canonical case joins to EXECUTED_BY; `evidence_ref` from applicable runs to PRODUCES_EVIDENCE; `product_owner_acceptance_ref` from exact requirement-scoped ACCEPTED_BY. When no qualifying artefact exists stay unavailable. Multiple valid refs remain distinct scoped/versioned identities. No issue or document status can cause a product transition.

At present PLANNED/NOT_TESTED is authoritative. When real links later exist, PARTIAL describes trace availability, not pass or fulfilment. Before adding any additional state vocabulary (including tested/accepted/rejected/superseded distinctions) obtain Owner-approved revision, define independent axes and exact qualifying evidence, verify changes and preserve earlier history. For a changed requirement/design/implementation/case/fixture evaluate downstream impact, require re-review and retain stale evidence as historical rather than current. Closure is non-vacuous: zero applicable verified evidence does not establish a product acceptance; absence of evidence is visible, not manufactured.

### A.5 WP03 pilot boundary

The synthetic documentary example, WP05 context rows, probes, issue #17 and PR #18 are useful historical context only. They are not product DESIGNED_BY/TRACKED_BY/IMPLEMENTED_BY/EXECUTED_BY/PRODUCES_EVIDENCE/ACCEPTED_BY records. IDs C1/T1/R1/E1/F1/K1/A1/R2/E2/P1/R0/E0 are namespaced within the sample, never product IDs. The separate pilot views reference exact canonical existing relations; no new semantic coverage or lifecycle edges. S01 control test and full release validation remain future work.

### A.6 Maintenance and acceptance

For later integration, preserve the baseline manifest, validate endpoints in both directions, check exact versions, provenance, scope, decision authority, no credit by inference and missing-reference consistency. WP04 performed the candidate negative mutation suite and separate computational quality review. Owner review, controlled publication, separately authorised merge, post-merge verification and final acceptance remain pending. No remote write or merge is authorised by this candidate. 
