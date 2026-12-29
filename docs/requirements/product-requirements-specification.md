# Product Requirements Specification — CyberRisk & AI Audit Intelligence Platform

| Field | Value |
|---|---|
| Document identifier | REQ-PRS-001 |
| Version | 0.1 — documentary approved; integration proposal |
| Date | 2026-12-29 |
| Release | V1.0 |
| Owner | Pedro Lamas |
| Baseline | `fcdad57e509513c70fd3bc676da03ec89718ad1c` |
| Status | Final Documentary Owner Acceptance APPROVED — 2026-12-29; integration and final Step acceptance separate |

## 1. Authority and interpretation

This specification consolidates the exact requirements and verification designs reviewed through Step 1.2 WP-01–05. It is subordinate to Master Project Charter v2.1, Development Roadmap v1.0, REQ-PLAN-001 v1.1, REQ-BASE-001, REQ-SRC-001 v0.1 and approved change decisions. The 403-point Coverage Inventory is immutable for this review. A conflict with an authoritative source requires Owner disposition; a catalogue does not supersede the Charter. The exact five reviewed E2 technical catalogues were preserved byte-for-byte in the accepted review archive. Following Final Documentary Owner Acceptance (WP05-DA-001), the two requirement catalogues have only status and appended review_record metadata updated; their exact technical wording, version, priorities, scope and historical review text remain unchanged. The three verification design CSVs remain byte-identical. All 198 exact requirement revisions are Approved at the documentary level; none is Implemented, Tested or Validated. This integration proposal records the approved content; successful repository integration and final WP-05/Step 1.2 acceptance require separate evidence and decisions.

### Current record authority and historical snapshots

The five catalogue files listed in §5 are the exact accepted current requirement and verification-design records. Lifecycle status is authoritative; revision identifiers containing `candidate` are retained as immutable reviewed identifiers, not an indication of unapproved status. [WP05-DA-001](wp05-final-documentary-owner-acceptance.md) and its [exact-row register](wp05-final-owner-acceptance-register.csv) establish documentary approval.

For source traceability use [WP-05 association review](wp05-source-association-review.csv) (1,147 distinct point/requirement pairs, exact `candidate_version`, `candidate_extent` and `final_documentary_approved_coverage`) and [WP-05 point review](wp05-source-point-review.csv) (403 distinct source points and final approved Full links). These current review fields supersede earlier planned/approved coverage fields only as a **current view**; historical fields are deliberately retained. [WP-05 backward reconciliation](wp05-backward-reconciliation.csv) records the current lifecycle separately from historical status. [WP-05 open decisions](wp05-open-decisions.csv) is the current view of the 24 groups and retained qualifications. The 12 Pending trace-only associations are not coverage credit. This is requirements-source review, not the formal Step 1.3 RTM.

The [WP-02/WP-03 FR source links](functional-requirements-source-links.csv), [WP-03 non-functional source links](non-functional-requirements-source-links.csv), [WP-03 candidate link review](wp03-integrated-candidate-link-review.csv), earlier point/decision registers and WP-04 review records are immutable **historical** snapshots of the previously accepted stages. They retain earlier versions, statuses and decisions deliberately; do not use them to calculate current coverage or substitute them for current catalogue identities. All 1,144 distinct WP-03 pairs remain represented in WP-05, with three additional accepted pairs; 627 prior version references differ from the approved current requirements (319 of 498 in the FR source-links file). The 646 non-functional source-link rows are historical and do not contain a requirement version. Their provenance is preserved, rather than silently rewriting past approvals. See [quality report](requirements-quality-review-report.md) for reproduction from the current records.

## 2. Purpose and boundaries

One sector-neutral, open-source, evidence-first platform demonstrated in fictional Meridian Healthcare Group (MHG); exclusively synthetic data and controlled authorised laboratories. MHG represents the approved hospital profile of 300 beds and approximately 1,200 staff, with EHR/PACS/LIS/ERP/billing/IAM, endpoints, connected medical devices, networks, cloud and ICT suppliers. The stakeholder roles and decisions are simulated. No real patient records, credentials, confidential information, operational clinical inference, malicious ransomware execution, true production integration or public production deployment. Enterprise authentication, multi-tenancy, microservices and real connectors are excluded from V1.0. No claim of certification, legal opinion, professional independent audit, clinical validation or production readiness.

## 3. Functional coverage

| Module | Intended responsibility |
|---|---|
| M01 Asset & Business Process Inventory | Versioned assets, processes, owners, dependencies, criticality and AI inventory |
| M02 Cyber & AI Risk Assessment | Inherent/current/target residual risk; independent impact dimensions |
| M03 Controls & Compliance / UCF | Control catalogue, normative source/version, applicability, distinct many-to-many mappings |
| M04 Gap Analysis & Evidence | Separately assess design and effectiveness; preserve evidence provenance, integrity, finding history and explicit absence |
| M05 Risk Treatment | Mitigate, accept, transfer or avoid; owner, deadlines, decision and retest trace |
| M06 Executive Dashboard & Reporting | Auditor, risk and executive views, reconciled metrics, PDF/CSV/JSON outputs with simulation notice |
| M07 AI Governance & Risk | Inventory, intended purposes, data flows, risks, oversight, applicability and simulated deployment decisions |

Shared capabilities: Automated Audit Engine (at least 12 distinct executable deterministic checks across IAM, recovery, billing and AI); Evidence & Findings Service (Test–Evidence–Finding–Risk–Control–Action, SHA-256, timestamps, state and history); AI Security Evaluation (small isolated local LLM, synthetic adversarial tests and golden dataset); AI Audit Assistant (read-only, evidence-referenced suggestions, human review); Financial Risk Engine (deterministic billing, delay, recovery, loss, costs and sensitivities); REST API (local asset, control, audit, finding, risk and report endpoints); Dashboard (persistent data, auditor/GRC/management views, query-derived charts).

The normative individual requirement statements, not this summary, specify the obligations and their planned evidence. Source-point and association registers retain reviewed obligations independently for module, capability, scenario, deliverable, gate and cross-cutting rule.

## 4. Scenario scope

- **S01 — Privileged Identity Compromise / IAM Control Failure.** First end-to-end vertical slice. Synthetic identities, roles, membership, privileges, MFA, review, authentication events and policy. Evaluate scoped control failures and explicit missing/invalid evidence; preserve exact evidence-to-finding-to-risk-to-control/action trace and qualified retest/human decision. A failure is not proof of actual compromise; monetary effect requires explicit causality and no overlap with S02.
- **S02 — Ransomware / Service Disruption, Billing & Revenue Exposure.** Simulate unavailability only. EHR/PACS/ERP dependencies, backups, RTO/RPO, recovery evidence, queues, daily billing and extraordinary costs. Distinguish affected, delayed/recoverable and permanently lost revenue, response costs and sensitivity inputs. Clinical harm and continuity remain non-monetary and independent.
- **S03 — AI-002: Application Security, Governance & Financial Integrity.** Screen AI-001 Medical Imaging AI and AI-003 Demand Forecasting AI; deep AI-002 assessment. Distinguish completed and reviewed outputs from assigned scope. D-006 remains pending: proposed clinical documentation branch is documentary GRC only; executable synthetic administrative billing documentation is subject to approved scope and protocol. Evaluate prompt injection, contamination, leakage, output validation and human oversight in the authorised administrative context. No clinical inference or therapeutic decisions. Limited tests cannot establish safety, lack of bias or legal compliance.
- Third-party risk is transversal to S02/S03; limited synthetic assessment, not a fourth scenario.

Shared requirements are implemented once when appropriate; scenario-specific obligations remain distinguishable. Release totals are not imposed on S01 alone.

## 5. Normative catalogue and verification design

| File | Content |
|---|---|
| [functional-requirements-catalogue.csv](functional-requirements-catalogue.csv) | 122 FR |
| [non-functional-requirements-catalogue.csv](non-functional-requirements-catalogue.csv) | 13 NFR, 19 SEC, 22 DAT, 22 CON |
| [requirements-verification-criterion-register.csv](requirements-verification-criterion-register.csv) | 327 exact acceptance-criterion slices, attached to requirement versions |
| [requirements-verification-case-catalogue.csv](requirements-verification-case-catalogue.csv) | 964 versioned verification-case designs; 329 Positive, 315 Negative, 127 Boundary, 193 Review |
| [requirements-acceptance-verification-matrix.csv](requirements-acceptance-verification-matrix.csv) | 992 exact requirement/criterion/case relations, methods, phases and decision references |

FR/NFR/SEC/DAT/CON are distinct identifier families. Each requirement carries the 18 REQ-PLAN-001 attributes including statement, source, rationale, priority, acceptance criteria, verification method, dependencies, scope, lifecycle, version and review/implementation/verification references. Exactly 196 Must and two Should; no change to priority in consolidation. Phase and module/milestone namespaces must remain distinct. All 198 exact revisions are documentary Approved under WP05-DA-001; all 964 cases remain NOT_TESTED. A correctly written expected result is not observed product evidence. Actual verification requires a versioned controlled fixture/reference, procedure, oracle, observed outcome, provenance, scope, reviewer and applicable decision closure. Final release verification belongs to Phase 10; actual scheduling follows individual responsible phases. This specification is not the formal Step 1.3 RTM.

## 6. Trace and release obligations

Preserve the 16 Charter gates AC-01–16 and every §10 deliverable, without declaring any gate satisfied. AC-04 requires at least 100 distinct valid requirement–control pairs, not duplicate versions. Count AI subsets within totals. AC-14 names FastAPI, Streamlit and SQLite as reference obligations pending Phase 1 architectural assessment; no substitution without change control and no definitive technology choice here. AC-15 80% line coverage concerns GRC domain logic including AI and finance, not current auxiliary tests. All release and methodology qualifiers remain in the authoritative Coverage Inventory and catalogue. [Source-point review](wp05-source-point-review.csv) and [association review](wp05-source-association-review.csv) preserve candidate design coverage and the subsequent exact approved documentary projection; [backward reconciliation](wp05-backward-reconciliation.csv) retains necessity and scope review, exact versions and relations. One eligible Full link per mandatory point is required; Partial links are not combined, twelve trace-only Pending entries earn no credit.

## 7. Security, privacy, audit and data constraints

Apply least privilege, secure configuration, input validation, evidence immutability/integrity and reproducible controlled verification. Distinguish implemented control, effectiveness, and legal compliance. Evidence absence, invalidity or stale/mismatched provenance cannot support favourable conclusions; retain original evidence, prior states, history and decisions. No real personal or sensitive data. AI outputs are untrusted and may not autonomously modify evidence, approve findings or decisions. Require human review, provenance and constrained access. Separate normative obligations, voluntary standards, guidance and simulated mappings; regulatory applicability and exact source/version revalidation are Phase 2 work. Ordinal risk scores are not probabilities or monetary losses. Keep source and formula assumptions, sensitivity and financial causality auditable. Product runtime dependencies, including model code/weights, must be free/open-source subject to licence review; commercial development assistance cannot be mandatory runtime dependency.

## 8. Retained qualifications

See [open decisions](wp05-open-decisions.csv) (24 OPEN), [conditional dispositions](wp05-conditional-dispositions-retained.csv) (11 candidate Must options under Phase 2 final check-selection policy and two accepted Should dispositions with future protocol decisions pending), and [trace-only register](wp05-trace-only-retained.csv). No premature assertion that a candidate check satisfies the twelve-check minimum, no unapproved new SLA or accessibility certification. NFR-010 and NFR-013 are explicitly Owner-approved to remain Should, without promotion, new gate, performance budget, SLA or accessibility certification. A-P05 remains OPEN for workload, budget if any, task protocol and future evidence. QR-017 remains conditional on final Phase 2 selection; its documentary disposition does not approve each check for execution. D-006 and regulatory applicability remain outstanding. Prior Phase 0 limitations and deferred environment/repository/Codex assurance, pending workspace/editor ADRs and architecture assessment remain in their authoritative governance records.

## 9. Change and acceptance

E4 Owner acceptance on 2026-12-29 permits documentary retirement of 35 source-point vetoes and disposition of 28 findings with retained verification conditions; see [quality report](requirements-quality-review-report.md), [gap register](wp05-mandatory-gap-disposition-register.csv) and [finding register](wp05-finding-disposition-register.csv). No silent change to an approved baseline. On 2026-12-29 the Owner accepted all three final documentary review points, including the two Should dispositions and recorded limitations (WP05-DA-001). The exact current-revision reconciliation establishes 403/403 approved documentary links with no product verification credit. Publication requires a separate GitHub Flow authorisation, reviewed PR, separately authorised Squash and Merge and post-merge exact readback. Final WP-05 and Step 1.2 acceptance remain separate from this checkpoint. Step 1.3, architecture and implementation remain out of scope.
