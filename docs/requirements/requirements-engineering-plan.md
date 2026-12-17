# Requirements Engineering Plan — V1.0

| Attribute | Value |
|---|---|
| Document ID | REQ-PLAN-001 |
| Version | 1.1 · product target V1.0 unchanged |
| Date | 2026-12-14 |
| Project | CyberRisk & AI Audit Intelligence Platform |
| Owner | Pedro Lamas |
| Status | Owner approved and integrated on 2026-12-14 for [Finding 02 · Issue #15](https://github.com/pmclamas/cyberrisk-ai-audit/issues/15) · [PR #16](https://github.com/pmclamas/cyberrisk-ai-audit/pull/16) · [4f0ca60](https://github.com/pmclamas/cyberrisk-ai-audit/commit/4f0ca604a81de4770c7e5d7f33ff7d0cacc1c26b) |
| Prior accepted revision | [v1.0 at the review base](https://github.com/pmclamas/cyberrisk-ai-audit/blob/a32aae18657e5de07df73aee56c03523298f7815/docs/requirements/requirements-engineering-plan.md) · accepted and integrated via [PR #12](https://github.com/pmclamas/cyberrisk-ai-audit/pull/12) on 2026-12-11 |
| Amendment base | `a32aae18657e5de07df73aee56c03523298f7815` |
| Step closure | 2026-12-14 · Owner accepted Step 1.1 with recorded limitations · [Project state](../../PROJECT_STATE.md) |
| Phase / Step | Phase 1 / Step 1.1 method · coverage refinement integrated during Step 1.2 planning |
| Step 1.1 reference commit | `23d9e25c63d3b3c69effcfb27f810bc34eed9577` |
| Repository path | `docs/requirements/requirements-engineering-plan.md` |

## 1. Purpose and scope

Define the controlled process for deriving, classifying, approving, tracing, changing and verifying requirements for product release V1.0. This plan specifies the **method**, not the complete Product Requirements Specification (PRS). No requirements are implemented, tested or validated merely by documenting them.

This plan is subordinate to the approved Master Project Charter v2.1, the Development Roadmap v1.0 and explicit approved change decisions. The project is a sector-neutral evidence-first platform demonstrated only with synthetic Meridian Healthcare Group (MHG) scenarios. The engineering baseline comprises seven shared GRC modules (M01–M07), three deep scenarios (S01–S03), shared capabilities and sixteen release gates (AC-01–AC-16). S01 is the first end-to-end vertical slice. No definitive technology stack is selected in Step 1.1.

## 2. Authoritative sources and precedence

| Source | Identifier / version | Role |
|---|---|---|
| Explicit documented Owner Acceptance and approved change records | Including M00 acceptance, 2026-12-11 | Authority for decisions and accepted deviations, subject to change control |
| Master Project Charter | GOV-CHARTER-001, v2.1 | Product mission, scope, constraints, modules, scenarios and release gates |
| Development Roadmap | GOV-ROADMAP-001, v1.0 | Phase boundaries, sequencing and milestone gates |
| Repository Governance Policy | GOV-REPO-001, v1.0 | Changes, repository traceability and acceptance |
| Repository Security Baseline | SEC-REPO-001, v1.0 | Evidence-backed repository security controls and limitations |
| Development Environment Baseline / Validation | ENV-BASE-001 / ENV-VAL-001, v1.0 | Historical operating context, observations and open findings |
| `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md` | At reference commit | Execution, collaboration and security guardrails |
| PRS, RTM, ADRs | Future approved versions | Refinements that must not silently override higher-level scope |

**Conflict rule:** do not silently prefer a newer file, a conversation, or an ADR over approved scope. Record the contradiction, identify its precise sources and effective dates, evaluate impact, and obtain an explicit Owner disposition before updating the approved baseline. A handover statement is not proof that repository documentation was integrated. Historical observations remain historical; do not overwrite original evidence.

## 3. Requirement taxonomy

| Prefix | Type | Definition | Typical verification |
|---|---|---|---|
| `FR` | Functional Requirement | Required product behaviour or capability | Functional / integration test or demonstration |
| `NFR` | Non-Functional Requirement | Measurable quality attribute, e.g. reliability, maintainability, performance, reproducibility or accessibility | Measurement, inspection or test |
| `SEC` | Security & Privacy Requirement | Product protection, isolation, trust, authorised access, confidentiality and integrity requirements | Security test, analysis or inspection |
| `DAT` | Data & Evidence Requirement | Data semantics, provenance, integrity, retention, versioning and relationships | Data integrity test and inspection |
| `CON` | Constraint | Binding boundary, policy, licensing, environment, scope or design restriction | Inspection and compliance with approved constraint |

Domains are **tags**, not extra ID classes: `GRC`, `AUDIT`, `IAM`, `RESILIENCE`, `FIN`, `AI`, `REG`, `REPORT`, `PLATFORM`. More than one tag is permitted. Cross-cutting requirements should not be duplicated by scenario unless separately testable behaviour genuinely differs.

## 4. Requirement identifiers and lifecycle

- Stable identifiers: `FR-001`, `NFR-001`, `SEC-001`, `DAT-001`, `CON-001`; three digits initially, extend if needed without renumbering existing IDs.
- IDs are globally unique within their prefix, are assigned in a controlled register, and are **never recycled** after withdrawal.
- Release gates retain exactly `AC-01`–`AC-16` and **are not requirement IDs**. Roadmap milestones `M00`–`M10` are distinct from functional modules `M01`–`M07`. Engineering/step acceptance IDs belong to a separate namespace (e.g. `AC-S1.1-01`) and do not replace product release gates.
- Requirement states: `Proposed`, `Approved`, `Implemented`, `Tested`, `Validated`, with separate `Deferred`, `Superseded`, or `Rejected` dispositions when applicable. Later states must not be inferred automatically from earlier ones.
- A test outcome uses `PASS`, `FAIL`, `INCONCLUSIVE`, or `NOT_TESTED`. Requirement validation is a deliberate review supported by evidence, not synonymous with a passing isolated test.
- Version all baselines; preserve the original wording, change history, rationale and supersession links.

## 5. Mandatory requirement record

| Field | Rule |
|---|---|
| `requirement_id` | Unique immutable ID |
| `title` | Short and specific |
| `statement` | One unambiguous, affirmative and testable obligation where practicable |
| `type` / `domains` | One taxonomy type; one or more domain tags |
| `source` | Document ID, version, section and/or approved decision reference |
| `rationale` | Why the requirement exists |
| `priority` | `Must`, `Should`, or `Could`; baseline-mandated requirements cannot be downgraded without change approval |
| `acceptance_criteria` | Observable success/failure conditions with explicit thresholds where appropriate |
| `verification_method` | `Test`, `Inspection`, `Analysis`, or `Demonstration`; may be combined |
| `dependencies` | Requirement IDs and architectural / methodology decisions as relevant |
| `scope_links` | Applicable `M01`–`M07` modules, S01–S03 scenarios, shared capabilities, `AC-01`–`AC-16` gates and target phase(s) |
| `status` / `version` | Lifecycle status and controlled revision |
| `owner` / `review_record` | Responsible owner and Owner Acceptance evidence |
| `implementation_refs` / `verification_refs` | Links when actually available; explicit `Not yet available` otherwise |

Optional: assumptions, unresolved questions, threat references, sensitivity classification, evidence format and change-request link. The PRS must distinguish **normative requirement** from **explanatory note**, **assumption** and **proposed option**.

## 6. Requirements derivation and quality review

1. Extract explicit mandatory commitments from the Charter, preserving caveats and scope exclusions.
2. Separate product behaviour from quality attributes, security requirements, data semantics and non-negotiable constraints.
3. Identify stakeholders and actors: auditor, GRC analyst, executive, simulated clinical safety lead, DPO, AI owner and other MHG roles. Simulated stakeholder records are not independent professional approvals.
4. Refine each obligation into atomic, internally consistent, observable statements. Do not select technology to compensate for an ambiguous requirement.
5. Attach provenance, scenario/module/release-gate links, acceptance criteria and planned verification.
6. Review for completeness, ambiguity, consistency, feasibility, necessity, security/privacy and non-duplication.
7. Record conflicts and unresolved method decisions; request Owner approval for material decisions; baseline the approved PRS and RTM.

Reject vague requirements such as “secure”, “fast” or “compliant” unless operationalised. Do not infer a production-grade feature, real connector or clinical capability from a demonstration scenario. No absence of evidence shall produce a favourable finding. Keep control implementation, control effectiveness, requirement assessment and risk states distinct.

## 7. Mandatory product-scope coverage checklist

PRS and RTM must cover the following **without treating the gate as already met**:

| Scope | Required derivation coverage |
|---|---|
| Modules | M01 Asset & Business Process Inventory; M02 Cyber & AI Risk Assessment; M03 Controls & Compliance/UCF; M04 Gap Analysis & Evidence; M05 Risk Treatment; M06 Executive Dashboard & Reporting; M07 AI Governance & Risk |
| Scenarios | S01 Privileged Identity; S02 Operational Resilience, Billing & Financial Risk; S03 AI Security & Governance, including AI-002 deep assessment |
| Shared capabilities | Audit Engine, Evidence & Findings, AI Security Evaluation, read-only AI Audit Assistant, deterministic Financial Risk Engine, local REST API, persistent dashboard |
| Release gates | AC-01–AC-16, with count targets, evidence states, checks, local AI evaluation, financial reconciliation, reporting, coverage, release integrity |
| Charter §10 deliverables | Review every GRC and audit, AI, finance and engineering deliverable independently of gate identifiers. Preserve the limited third-party assessment across S02 and S03. |
| Constraints | Exclusively synthetic MHG data, authorised isolated labs, no real malware or clinical execution, no real production connectors, no production deployment, no enterprise auth/multi-tenancy/microservices V1.0, free/open-source runtime and model dependencies |
| Cross-cutting | Provenance, versioned mappings, applicability before compliance claims, clinical harm not monetised, no duplicate financial loss, read-only AI recommendations requiring human review |

Gate identifiers measure **presence** only. Reconcile the [source inventory](coverage-inventory.csv) against Charter §§1–11 before reviewing any derived mappings. Its individual review points expose separate obligations, thresholds, exclusions and qualifiers. Keep the six views separate. For example, a link to FastAPI leaves six other AC-14 points unresolved. The Financial Assumptions Register still needs its own trace even if all gates have full links.

**Specific caution:** AC-14 names FastAPI, Streamlit and SQLite. These are currently a reference implementation tied to a release gate, not evidence that a definitive stack was already approved. Any change affecting AC-14 requires change control.

## 8. RTM model and coverage rules

One requirement can map to multiple source clauses, modules, scenarios and release gates; a release gate can map to many requirements. Represent true many-to-many links rather than compressing them into an ambiguous comma-delimited source of truth.

Minimum RTM relationships:

`Source/Decision -> Requirement -> [Module, Scenario, Shared Capability, Release Gate] -> [ADR/Design] -> [Issue] -> [Implementation/Commit/PR] -> [Test] -> [Evidence] -> [Owner Acceptance]`.

**Phase 1 completeness checks:**

- 100% of approved requirements have an explicit authoritative source, acceptance criterion, planned verification method, status and target phase.
- For each group, require a reviewed full link for **every** expected point. One valid reference establishes presence only. Count distinct points using the independent inventory as denominator. Missing, partial, pending and gap records receive no credit. A gap overrides any link to its point. Record its reason, owner and closure condition.
- Report planned derivation separately from links to approved revisions. Check the actual wording, acceptance criteria, verification and review evidence using the [coverage review procedure](coverage-review.md). Reject orphan or stale references. Technical verification and release acceptance require separate evidence.
- Resolve blocking gaps before milestone M01. An accepted exception retains its gap and rationale until approved change control revises the source and expected set. Never remove an obligation to improve a result.
- Requirements without implementation or test evidence retain `Not yet available`; no fictitious test, issue, PR, ADR or pass result.
- Mapping `direct`, `partial`, and `thematic` for future UCF control/requirement relationships is **not equivalence**, and is distinct from engineering RTM coverage.
- Forward and backward trace checks must detect orphan requirements and untraced implementation artefacts as implementation begins.

Suggested future RTM fields include `point_id`, `requirement_id`, `source_ref`, `module_id`, `milestone_id`, `scenario_id`, `capability_id`, `release_gate_id`, `phase_id`, `design_ref`, `adr_ref`, `issue_ref`, `implementation_ref`, `test_ref`, `evidence_ref`, `owner_acceptance_ref`, `status` and `gap_id`. Keep `module_id=M01` (inventory functionality) separate from `milestone_id=M01` (Phase 1 acceptance). Neither is a PRS identifier.

### 8.1 Proposed application in Step 1.2

- **WP-01 · Source Mapping** reconciles the inventory with the approved Charter before derivation. Check omissions and duplicate obligations, retain conditions and record open decisions.
- **WP-05 · Quality Review** checks both directions against the same revision, examines the substance of each link and reports the uncovered points, affected groups and blocking decisions.
- **AC-S1.2-05 · Proposed revision** requires a reviewed derivation for every mandatory point of AC-01–AC-16 and every §10 deliverable. Report uncovered points individually. A tracked gap cannot satisfy the criterion. Check planned links before Owner review and reconcile approved revisions after the decision. Apply the same counting rule to module, capability and scenario reviews.

This refines one of the ten proposed criteria across the existing five work packages. Approval of the Step 1.2 plan, PRS drafting, the Step 1.3 RTM and milestone M01 remain separate decisions.

## 9. Change control

A material requirement change must record: change ID, proposer, date, old/new text, rationale, affected scenarios/modules/gates, impact on security/privacy/regulatory/AI/financial claims, cost/sequence impact, alternatives and Owner disposition. Update Charter/Roadmap where scope or gate changes; update PRS, RTM and dependent ADRs coherently. Use GitHub Flow, a work Issue, controlled branch, review and Squash Merge. Direct changes to protected `main` are prohibited.

An editorial clarification may use proportionate review, but must not secretly reduce testability or scope. Superseded requirements retain history. Do not move to Step 1.2 without Step 1.1 final Owner Acceptance.

## 10. Deferred decisions and phase boundaries

- Step 1.4–1.7: domain boundaries, architecture alternatives, API/security boundaries, package structure and AI-002 workflow decision. The proposed two AI-002 workflows in D-006 are **not approved requirements** until explicitly resolved.
- Phase 2: legal applicability and primary-source revalidation, risk aggregation and clinical escalation, audit/evidence taxonomy, financial methods and thresholds.
- Phase 3: physical schema, migrations and synthetic fixtures.
- Phase 8: isolated local LLM feasibility, licence checks, evaluations and golden dataset execution.
- Phases 9–10: integration, full gate verification, release checks and Owner release approval.
- ENV-F001–003 and deferred engineering security assurance remain open; see reconciliation register.

## 11. Step 1.1 documentation verification

Documentation verification shall inspect: document identity/version/status; conformity with Charter v2.1, Roadmap v1.0 and governance policies; taxonomy and ID uniqueness; trace rules; coverage rules; open-decision handling; absence of premature stack decisions; UTF-8/LF, final newline and Markdown integrity; and preservation of historical evidence.

The Owner accepted the integration evidence and closed Step 1.1 on 2026-12-14. See the [reconciliation register](baseline-reconciliation-register.md) for the assessment history. Static checks do not prove product compliance, functional behaviour or host configuration effectiveness.

## 12. References

- [Master Project Charter v2.1](../governance/master-project-charter.md)
- [Development Roadmap v1.0](../governance/development-roadmap.md)
- [Repository Governance Policy](../governance/repository-governance.md)
- [Repository Security Baseline](../governance/repository-security-baseline.md)
- [Development Environment Baseline](../development/environment-baseline.md)
- [Development Environment Validation](../development/environment-validation.md)
- [Agent Instructions](../../AGENTS.md)
- [Contribution Guidelines](../../CONTRIBUTING.md)
- [Security Policy](../../SECURITY.md)
- [Baseline Reconciliation Register](baseline-reconciliation-register.md)
- [Coverage review procedure](coverage-review.md) and [Charter review points](coverage-inventory.csv)
