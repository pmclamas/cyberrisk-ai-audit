# WP-02 — Functional Requirements Consolidation & Quality Review

| Field | Value |
|---|---|
| Project | CyberRisk & AI Audit Intelligence Platform V1.0 |
| Phase / Step / WP | 1 / 1.2 / WP-02 |
| Review date | 2026-12-22 |
| Owner | Pedro Lamas |
| Status | Documentary candidate v0.2 — Owner review pending; WP-02 OPEN |
| Baseline | 3a97bc3f17691a8ba4a3d89644b4c81e7a547498 (live protected main verified) |
| Sources | GOV-CHARTER-001 v2.1; GOV-ROADMAP-001 v1.0; REQ-PLAN-001 v1.1; REQ-SRC-001 v0.1 and integrated 403-point inventory; PR #18 S01 example; dated interim Owner decisions |
| Scope | FR-001–122 only; no application implementation, stack selection, formal RTM, or release acceptance |

## 1. Deliverable and provenance

The review package contains 122 functional requirement records, 498 distinct candidate source-point-to-requirement links and 403 individual point dispositions. It is a **reconstructed consolidation candidate**, not a byte-for-byte export of the original batches. The earlier full statements, acceptance criteria and link sets were not available as a version-controlled catalogue. The dated private continuity records preserve IDs, titles, batch approval, rationale, constraints and earlier check results; the pinned repository supplies authoritative scope. Minor title/wording normalisations, regenerated source associations and candidate acceptance conditions require review of this exact revision. Earlier batch-level link counts are historical and are not directly comparable or added together. The original conversation and continuity records are not overwritten. If exact earlier drafts become available, reconcile any substantive differences before approving the candidate.

The Owner approved FR-001–048, FR-049–058, FR-059–075, FR-076–097 and FR-098–122 in successive interim reviews on 2026-12-22. The latest approval authorises consolidation. It does not confer final acceptance upon this reconstructed version. All candidate records remain Proposed; all implementation and verification references are Not yet available. Version 0.2-candidate is a proposed review identifier, not an integrated repository document version.

## 2. Catalogue and source disposition

| Block | Scope | IDs | Count |
|---|---|---|---:|
| A | M01–M05 shared GRC | FR-001–040 | 40 |
| B | Audit engine and S01 | FR-041–058 | 18 |
| C | S02 and finance | FR-059–075 | 17 |
| D | S03 and AI governance | FR-076–097 | 22 |
| E | API, M06 dashboard/reporting | FR-098–122 | 25 |
| | Total | | 122 |

The catalogue has the 18 mandatory fields in REQ-PLAN-001. The long-form source-links table preserves candidate pairs, not the formal Step 1.3 RTM. Point review reconciles the accepted inventory exactly. A candidate link means potential derivation, not a fully reviewed or approved semantic link.

| View | Expected | Candidate-linked | Open non-FR primary allocation |
|---|---:|---:|---:|
| Release gates | 78 | 67 | 11 |
| Deliverables | 52 | 42 | 10 |
| Modules | 41 | 41 | 0 |
| Shared capabilities | 39 | 39 | 0 |
| Scenarios | 62 | 62 | 0 |
| Rules | 131 | 105 | 26 |
| Total (inventory reconciliation, not a product coverage percentage) | 403 | 356 | 47 |

47 distinct points have a proposed non-FR/engineering allocation, including AC-15/16, source revalidation, licensing, data integrity, scope and release deliverables. These are **open**, not satisfied or waived. A linked point can also require distinct NFR/SEC/DAT/CON derivation (e.g. isolation, evidence integrity, controlled transactions, reproducibility, authorisation and named gate constraints). WP-03 must reconcile both linked cross-cutting and unlinked points without inventing functional requirements to inflate coverage. WP-04 must reconcile the full PRS before Step 1.3 formal RTM work. The exact accepted execution-plan criteria remain controlling: no AC-S1.2-05 claim until all mandatory release/deliverable points have reviewed actual derivations, not simply tracked gaps.

## 3. Semantic review: major invariants and overlap

| Focus | Candidate records | Documentary observation / acceptance limitation |
|---|---|---|
| AC-01, AC-02, AC-03 | 001, 002, 006, 007, 015 | 6 processes, >=30 assets including 3 AI, >=30 risks including >=8 AI and >=6 AI-002 within AI, >=50 controls including >=10 AI. Release targets, not per-slice minimums. No fixture population tested. |
| AC-04 / SM-001 | 017, 018 | >=30 distinct outcomes incl >=10 AI, >=100 distinct valid logical outcome/control pairs, source/version/rationale and review; no historical duplicate credit, no equivalence. Detailed identity/validity methodology pending. |
| AC-05 / SM-006 | 034–040, 058 | >=15 actions incl >=5 AI; ownership, date, decisions, independent state; four treatment strategies preserved. Valid comparable fresh retest plus simulated human review for mitigation closure. No automatic risk decrement or destruction of original finding. |
| AC-06/07 / SM-003/004 | 076–081 | AI-001/003 screening only, AI-002 deep, workflow specificity independent of D-006; regulatory applicability and simulated oversight/decision recorded. |
| AC-08 | 024–033, 046 | Keep execution, implementation, effectiveness, requirement assessment and treatment independent. Evidence or explicit absence; hash match does not establish authenticity. FR-046 orchestrates existing register, not duplicate. Exact inconclusive and manual assessment ID/nullability definitions outstanding. |
| AC-09 | 112, 114–116 | UCF, Internal Audit Report, NIS2 and separate voluntary DORA benchmark. No legal opinion or regulatory revalidation performed. |
| AC-10 / RD-004 | 058, 075, 097 | Three deep traces and retests, first S01 vertical slice. FR-074 limited transversal supplier scope only. |
| AC-11 | 042–048, 051–055, 060–065, 091 | Five S01 and six S02 candidate check functions plus at least one distinct deterministic AI check are plausible candidates for >=12 logical checks across four domains. No executed check, no fixed final allocation, and no counting stochastic trials, fixtures, versions or repeated executions. FR-060 SPOF requires explicit decision policy before counting. |
| AC-12 | 082–096 | Actual isolated local model, independent golden cases, adversarial evaluation and separate assistant evaluation required later. FR-091 deterministic control test is separate from LLM trials. Authorisation outside model, human review, no evidence changes, measured denominators. |
| AC-13 | 067–073 | Deterministic calculations, explicit parameters, EUR, distinct affected/delayed/recoverable/permanent/cost outputs, three sensitivities, formula audit and cross-scenario overlap. Illustrative arithmetic only, exact methodology later. |
| AC-14 | 098, 105, 110, 119–122 | FastAPI/Streamlit/SQLite named reference gates retained subject to architecture review and formal substitution change control. All three export formats have a simulation notice inside each file. No stack selected. |
| AC-15/16 | Point review only | Engineering/non-FR obligations remain open, including >=80% GRC domain-line coverage including AI and finance, clean install, licence checks, no secrets/real data and versioned release. |
| Reporting reuse | 111–118, 119–122 | Domain records are authoritative; reports are views/exports, FR-119–121 format-specific behaviour, FR-122 shared provenance and notice. FR-109 defines KPIs; FR-110 independently reconciles against persistent data. No full CRUD or every artefact in every format inferred. |

Further consistency review: FR-006 and FR-076 share AI identities but distinguish inventory from assessment depth; FR-014 and FR-078 distinguish shared AI risk linkage from scoped assessment; FR-027–033 and FR-046 distinguish stored evidence and run-to-review workflow; FR-035 and FR-040 distinguish treatment strategy from evidence-based closure; FR-050 and FR-051 distinguish effective policy context from MFA execution; FR-057/073 separate causal S01 exposure from cross-scenario reconciliation. No exact duplicate titles or statements found; semantic overlap remains a review subject, not a guarantee of absolute non-duplication.

## 4. Quality findings and disposition

| ID | Finding / risk | Disposition before relevant acceptance |
|---|---|---|
| QR-01 | Original exact full batch records unavailable; regenerated candidate differs in wording and links. | **Open, Owner**: review exact v0.2-candidate, compare original drafts if available, approve amendments or request corrections. No retroactive acceptance. |
| QR-02 | 47 inventory points lack functional links; some linked points also contain cross-cutting obligations. | **Open, WP-03 / WP-04**: individual proposed allocations retained; derive and review all required non-FR records and engineering trace. No gap receives coverage credit. |
| QR-03 | Candidate point associations do not demonstrate semantic completeness of each link. | **Open, Owner / WP-04**: inspect wording, criteria, verification and authority for every point; mark Full only per approved coverage procedure. No Full or approved semantic status in this package. |
| QR-04 | Potentially composite/overlapping requirements, particularly orchestration/demonstration, report exports and quantitative release targets. | **Candidate refinement**: keep distinct domain functions and integration acceptance; explicitly separate release populations from immediate operations. Review whether atomic decomposition is required without recycling IDs. |
| QR-05 | Detailed test or scoring rules not yet specified: 5x5 aggregation/clinical escalation, source adequacy, effective IAM, RTO/RPO/billing deadlines, taxonomy, exception/closure authority, finance units/rounding and AI metric thresholds. | **Open, Phase 2**: validate methodology before coding; exact executable acceptance conditions derived there. No invented thresholds. |
| QR-06 | Authorisation, isolation, provenance, immutable versions, access, secure exports and transaction guarantees are not fully expressed as FRs. | **Open, WP-03**: derive SEC/DAT/NFR/CON; architecture threat modelling and validation later. |
| QR-07 | Named AC-14 stack terms could be misread as selected architecture. | **Candidate clarification**: preserve FastAPI/Streamlit/SQLite reference gates; evaluate alternatives and formal change control for replacement, no definitive selection. |
| QR-08 | AI-002 workflow design D-006, model/runtime code/weight licences and workstation feasibility unresolved. Regulatory applicability and source currency pending. | **Open**: D-006 Owner decision/Phase 1–2; Phase 2 primary-source revalidation, Phase 8 model evidence, final pre-release checks. No clinical execution or claim of current legal applicability. |
| QR-09 | Reconciliation of historical repository snapshots and remaining ENV-F001–003, deferred assurance tasks and workspace/editor ADRs. | **Open**: preserve existing limitations; do not silently close or recharacterise in WP-02. |

The rationale, verification plans, target phases and dependency edges are proposed documentary refinements. Scope links are planning metadata; they do not prove complete traceability. The candidate uses Must throughout because obligations derive from approved scope; candidate check designs and exact implementation details remain subject to methodology and architecture assessment. No new functional feature was intentionally added; review wording and dependencies to detect unintended scope expansion.

## 5. Documentary validation actually performed

Using the pinned remote content and Python standard library over the generated CSV files:
- 122 unique sequential FR IDs, all 18 mandatory fields populated: PASS.
- Valid FR type, Proposed status, Must priority, recognised domain tags: PASS.
- No claimed implementation or verification references: PASS.
- No unknown or self-referential FR dependency and no directed dependency cycle: PASS.
- 122 distinct titles and statements: PASS (exact text, not semantic proof).
- 403 point IDs, source text and section equal the pinned inventory: PASS.
- 498 unique valid candidate links, no orphan active FR, point and long-form links reconcile: PASS.
- Every inventory point has a candidate FR association or explicit open non-FR allocation; none is marked Full: PASS.
- CSV UTF-8/LF with final newline: PASS.

These are structural and documentary checks only. The repository coverage checker has not been run on an approved PRS extract; no application tests, coverage measurement, runtime, legal revalidation, model trial, or release gate verification were performed. Actual PRS semantic coverage is NOT_ASSESSED. The 403 total is inventory reconciliation, not a coverage percentage.

## 6. Proposed next decision

Owner documentary review of this exact consolidation candidate: accept or return specific findings/amendments, including the reconstruction limitation and 47 explicitly open non-FR primary allocations. Only after documentary acceptance and separate authorisation prepare the controlled GitHub Issue/branch/commits/PR. No merge or WP-03 until the applicable WP-02 final acceptance and governance authorisations. Step 1.2 and Phase 1 remain open. No Step 1.3, application implementation, definitive stack, or release acceptance.

## 7. Engineering learning

A source point, an FR record, a candidate engineering mapping, a validated requirement and a verified release gate are different units of evidence. A link existing in a matrix cannot establish semantic coverage. Separating business behaviour from quality attributes, data semantics, security and constraints allows the architecture to be evaluated against the actual obligations instead of retrofitting requirements to a chosen stack.
