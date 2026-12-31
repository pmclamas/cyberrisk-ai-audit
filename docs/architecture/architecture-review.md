# System context and domain boundaries · Review record

**ARCH-REV-001 · v0.1 · S1.4-WP04 · 31 December 2026 · Documentary review**

The logical design gives each controlled change an accountable owner. A technical check supplies an observation. A separate authorised decision disposes of a finding or action. Neither a model output nor a report can perform that transition. The main review risk is that a reader could mistake a reference to a fact for authority to change it.

## 1. Scope and revision history

Pedro Lamas accepted the v0.1 checkpoints for WP01, WP02 and WP03 on 31 December 2026 and authorised WP04. The [input commit](https://github.com/pmclamas/cyberrisk-ai-audit/commit/70e1f77109110edc42bfa840058017a59d089cac) includes the approved [PRS](../requirements/product-requirements-specification.md) and [RTM](../requirements/traceability/requirements-traceability-matrix.csv). PR #32 was merged and Issue #31 closed as completed. Preserve the RTM historical input 01141ad. The [Charter](../governance/master-project-charter.md) v2.1 and [Roadmap](../governance/development-roadmap.md) v1.0 govern scope. These documents cover V1.0 logical boundaries. They neither select the definitive architecture nor complete M01.

| Revision in this set | Principal file and companion views | Change relative to the accepted checkpoint |
|---|---|---|
| ARCH-CTX-001 v0.2 | [System context](system-context-and-actors.md) and [diagram](system-context.svg) | Reconcile review status and handovers. Preserve the actor and interface tables. |
| ARCH-DOM-001 v0.2 | [Responsibilities](domain-responsibilities.md), [ownership](information-ownership.md) and [requirement review](architectural-requirements-review.tsv) | Reconcile logical decisions and A-P02 scope. Preserve all ownership rows and the exact requirement review file. |
| ARCH-FLOW-001 v0.2 | [Boundary rules](information-flows-and-trust-boundaries.md), [diagram](information-flows.svg), [operations](trust-boundary-register.tsv) and [walkthrough](scenario-boundary-review.md) | Clarify F35 writer interpretation and align status. Preserve all 48 original operations. |
| ARCH-REV-001 v0.1 | This record, [trace index](architecture-trace-index.tsv) and [decision impacts](decision-impacts.tsv) | Consolidate review evidence, exclusions and future work. The directory README is navigation. |

The integration revisions are distinct from the original checkpoints. Their acceptance requires explicit review of this change set. CTX-01–04 is historical approval shorthand. The WP01 source does not label four separate decisions with those identifiers. Use its numbered sections and IF identifiers for precise reference. Do not invent a mapping to the four example questions.

## 2. How to reproduce a trace

Start in the [approved matrix](../requirements/traceability/requirements-traceability-matrix.csv). Match both requirement ID and exact version in the review index and compare the approved row digest. Filter the trace index on the same pair. Read each design ID, version, path, anchor and basis together. For a reverse lookup filter on those five attributes and resolve each returned pair through the review index back to the matrix. Retain the qualification, rationale, decision references, conditional disposition and source scope. Source fields containing several IDs are display aids. Use the [typed relations](../requirements/traceability/requirements-traceability-relations.csv) for lifecycle and decision joins.

| Basis | Location | Rows |
|---|---|---:|
| INTERFACE | IF identifier in the context register | 85 |
| RECORD_FOCUS | O identifier in the ownership matrix | 325 |
| CROSS_CUTTING | ALL, ACCESS or GOV defined in the domain review section 5 | 34 |
| OPERATION | F identifier in the crossing register | 221 |
| PROSE | Explicit citations grouped by numbered section, scenario heading or INTRO before the first section | 38 |
| Total | 105 distinct combinations of design, revision, path, anchor and basis | 703 |

The index covers explicit requirement citations in the three logical design views and their registers, plus the designated review focus of every approved revision. Repeated mentions at the same location collapse to one row. The diagrams illustrate the source tables. Role labels, diagram arrows, scenario sample names and this review record do not create independent design claims. A section citation is context only. A record focus may identify a downstream consumer. None of the five bases implies write access, RTM membership changes or requirement satisfaction.

**Worked forward trace.** FR-095 at 0.3-wp05-e2-candidate concerns correction of a suggestion. Resolve IF-09 for context, O29 for the M07 review record, O17 as a protected downstream finding and F37 for the separate human action under IF-07. Reviewing the suggestion cannot change O17.

**Worked reverse trace.** Select ARCH-FLOW-001 v0.2, docs/architecture/trust-boundary-register.tsv, F37, OPERATION. The index resolves FR-095, SEC-017 and DAT-018 with exact versions. Inspect O29, the F37 rejection rule and the original evidence link. A stale correction is refused. F35 covers admission of an untrusted draft. Only an independently authorised F15 can change a reviewed finding.

## 3. Challenge review and proposed dispositions

| ID | Challenge and consequence | Disposition in this set |
|---|---|---|
| REV-01 | Three earlier checkpoints still requested review and described later work as pending. The historical CTX labels lack individual source anchors. | Update status and handovers in v0.2, preserve the v0.1 snapshots and use real section and register keys. Keep the historical labels out of the index. |
| REV-02 | The 153 DIRECT revisions and 153 distinct requirements in the crossing register could be mistaken for an identical population. | Reconcile the 139 shared IDs and both sets of 14 below. Preserve original classifications. |
| REV-03 | Nine context references are absent from rows with the same interface label. Adding writes to those interfaces would misplace authority. | Follow the explicit internal or human handovers below. Keep the source interface and actual operation distinct. |
| REV-04 | F35 names CAP-ASSISTANT as the source and O29 as a write. Reading this as a model write would violate read-only assistance. | Clarify the destination rule in ARCH-FLOW-001. M07 admits the draft. The assistant has no independent write. F37 preserves the original and records a separate disposition. |
| REV-05 | A deferred item can be cited by an operation. F09 could appear to complete CON-017. | F09 stages a permitted reference only. Keep source revalidation, lawful access, date and applicability review under D-P05. No compliance determination. |

No unresolved blocking conflict was identified within this documentary scope after the proposed dispositions. The Owner must review these resolutions. A new conflict affecting authority, approved scope or source identity requires renewed review before publication.

### Direct scope without a register citation

| Requirements | Review basis and residual work |
|---|---|
| CON-001, CON-007, CON-008 | Fictional context, local perimeter and single-operator limits apply across operations. Validate actual deployment and permissions later. |
| CON-013, CON-019 | Isolated evaluation, bounded assistance and limited assurance constrain AI and reports. Verify runtime and output scope separately. |
| DAT-002, DAT-009, DAT-012 | Apply referential integrity, history and synthetic classification across all handovers. Data constraints and enforcement remain open. |
| FR-091 | O14 and O15 carry deterministic policy checks. O28 identifies the evaluation distinction. FLOW-04 explicitly separates the two. |
| NFR-003, NFR-004, NFR-005 | Retain fixed inputs and methods for repeatability. Reproduce calculations and evaluation protocols without assuming identical generated answers. |
| NFR-007, NFR-008 | A-P02 covers substantive decision logic. Failure containment applies across observations and reports. Measurement and recovery tests remain outstanding. |

The reverse difference consists of 13 SUPPORTING requirements and one DEFERRED requirement. FR-058, FR-061 and FR-097 support scenario and evidence review. FR-085 through FR-089 and SEC-015 frame evaluation challenges. FR-119 through FR-121 describe representations. CON-018 constrains references. CON-017 retains its deferral under REV-05. No conditional option gains final selection.

### Indirect interface references

| Context | Requirement | Responsible operation and reason |
|---|---|---|
| IF-08 | DAT-017 | F29 records evaluation lineage after the model response. |
| IF-09 | DAT-018 | F35 admits a bounded suggestion. F37 preserves human correction history separately. |
| IF-09 | FR-095 | F37 requires an authorised human action through IF-07. |
| IF-11 | FR-109 | F44 derives the scoped result. F43 controls the definition. F45 displays it. |
| IF-12 | FR-114 through FR-118 | F44 assembles scoped report content or references independently controlled deliverables. F46 renders the approved snapshot. |

### Counterexamples and residual risks

| Attempt | Expected result on paper | Evidence still needed |
|---|---|---|
| Open an auditor view and reuse that choice as authority | F41 and F45 cannot authorise F15 or F24. OP-01 remains the only local operator. | Actual operation and resource denials under B-P01 |
| Close A1 with a passing E2 but no disposition | F23 may establish comparability. F24 denies closure. F25 and F17 remain independent. Trace P1 back through both observations and retain F1. | Controlled transition and event tests under C-P03 and B-P03 |
| Treat E0 as an observed failure or create a digest for missing bytes | Retain the incomplete artefact or explicit absence as appropriate. Reject malformed input separately. | Independent reference custody and admission evidence under C-P02 |
| Charge an S02 delay twice or count the same S01 effect again | F20 rejects unsupported aggregation. Continue to show care impact independently. | Approved allocation rules and recalculation under C-P05 |
| Accept a cited model instruction to replace evidence | Deny before O29 admission. Preserve O16 and O17. Restrict O19 and return only the permitted status. | Measured isolation, retrieval and invalid-output checks under B-P04 and B-P05 |
| Publish after required event loss or repeat an uncertain delivery | Withhold incomplete decisions, reconcile any released copy and avoid repeating the effect. | Interruption, retry and recovery evidence under C-P04 |

## 4. Decision impacts and alternatives

All 24 groups remain OPEN. The [impact register](decision-impacts.tsv) carries owner, authoritative topic and target, Step disposition, review focus, next decision, evidence needed and the 608 exact affected requirement revisions counted across groups. Each group uses the typed SUBJECT_TO_DECISION_GROUP relation. The same revision can occur in several groups. The focus is a review pointer only. The [source register](../requirements/wp05-open-decisions.csv) governs closure. No pending group is discharged here.

The following are candidates for formal [ADR review](../decisions/README.md). They have no allocated ADR identifiers. Pedro Lamas retains decision authority. Reconsider them against concrete architecture alternatives and the local workload before selecting enforcement mechanisms.

| Topic and related scope | Alternative considered | Logical preference and cost | Decision evidence |
|---|---|---|---|
| Shared identity · DOM-01 | Separate AI inventory in M07 | M01 owns O03 and M07 versions O25. This avoids duplicate identity but requires reassessment on change. | Purpose change with predecessor retained and stale assessment rejected |
| Evaluation and assistance · FLOW-04 | Give one inference interface shared permissions | Isolate purposes, retrieval and write authority. Additional validation and distinct protocols are required. Process placement remains open. | Compare resource feasibility, isolation and denial evidence |
| Evidence and events · FLOW-02, FLOW-05 | Accept a record first and reconcile mandatory lineage later | Block reliance until required evidence and events reconcile. This can delay availability. | Compare consistency strategies with interruption and recovery cases |
| Exposure · FLOW-01 | Trust all clients on the same host | Check each operation and resource. This requires explicit local identity and permission design. | Compare exposure and least privilege under AC-14 and CON-010 |

Keep the modular monolith as a candidate. Preserve the FastAPI reference gate pending documented change control. No package layout, runtime, licence assessment or deployment is selected. Keep D-006 open, clinical work documentary only and administrative evaluation conditional. Retain ENV-F001–003, deferred repository, host, editor and Codex assurance, pending workspace and editor ADRs, 11 conditional Phase 2 check options and both Should protocols. Product dependencies remain free and open-source. Use synthetic data only.

## 5. Acceptance evidence and handover

| Criterion | Documentary evidence | Remaining condition |
|---|---|---|
| AC-S1.4-01 | Pinned Git identities, 198 approved revisions, 24 open groups | Recheck baseline before publication |
| AC-S1.4-02 | Eight simulated roles, OP-01, 13 interfaces and scoped exclusions | Preserve context during integration |
| AC-S1.4-03 | Seven modules, seven shared capabilities and 32 owned record families | Validate enforcement in later design and testing |
| AC-S1.4-04 | 153 direct, 35 supporting and 10 deferred. 101 single, 81 multiple and 16 unassigned module scopes. 35 Phase 1 targets and 27 case designs across 11 revisions with 28 criterion links. | All designs remain NOT_TESTED. The other 24 targets retain their later schedules. |
| AC-S1.4-05 | Eight boundary groups and 48 operations including 39 perimeter and nine internal flows | No runtime authorisation or isolation claim |
| AC-S1.4-06 | Five S01 branches, reverse P1 trace, refusal without review and S02 and S03 counterexamples | No execution or effectiveness credit |
| AC-S1.4-07 | Review index, reverse reconstruction, decision impacts and REV-01 through REV-05 | Owner disposition of this consolidated revision |
| AC-S1.4-08 | Controlled integration procedure below | Publication, merge, post-merge verification, governance reconciliation and Final Owner Acceptance remain separate |

For integration, bind approval to the reviewed file set. Follow [repository governance](../governance/repository-governance.md). Confirm the base, branch, Issue, exact diff and head, review conversations and checks before any authorised squash. Verify the resulting main commit, parent, changed paths and blob identities after merge. Preserve limitations and obtain Final Owner Acceptance before closing the Step.

**Later RTM maintenance.** Review each potentially eligible design reference against [Appendix A](../requirements/requirements-traceability-matrix-specification.md) after the integrated commit exists. Require explicit scope and approval evidence, exact requirement ID and version, design ID and version, path and immutable commit. Exclude generic mentions, deferred work, unsupported cases and unapproved ADRs. Use a separate controlled change to add eligible typed relations, regenerate derived projections and verify both directions, qualifiers and unchanged execution states. This packet creates zero DESIGNED_BY relations. A merged document alone confers no product credit.
