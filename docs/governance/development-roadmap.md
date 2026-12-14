# Development Roadmap — V1.0

| Field | Value |
|---|---|
| Document ID | GOV-ROADMAP-001 |
| Version | 1.0 |
| Date | 2026-12-11 |
| Owner | Pedro Lamas |
| Status | Roadmap and RD-001–007 approved and integrated on 2026-12-11 via [PR #10](https://github.com/pmclamas/cyberrisk-ai-audit/pull/10) |
| Status review | 2026-12-14 · [Project state](../../PROJECT_STATE.md) |
| Scope reference | [Master Project Charter v2.1](master-project-charter.md) |

## 1. Roadmap baseline

Eleven phases (00–10), with milestone gates M00–M10. Milestone IDs are roadmap identifiers, distinct from the M01–M07 functional module identifiers in the Charter. The table defines planned dependencies and completion evidence. See [Project state](../../PROJECT_STATE.md) for current progress.

Before [PR #10](https://github.com/pmclamas/cyberrisk-ai-audit/pull/10), the baseline was `158888a1111e514c80721210b0b4244366a9c9dc` (24 tracked files). On 2026-12-11 the Owner accepted M00 at [23d9e25](https://github.com/pmclamas/cyberrisk-ai-audit/commit/23d9e25c63d3b3c69effcfb27f810bc34eed9577), closed Phase 0 with recorded limitations and authorised Phase 1.

| Phase | Workstream | Dependency | Milestone / completion evidence |
|---|---|---|---|
| 00 | Project Foundation & Kickoff | — | M00: accepted Charter, roadmap, engineering foundation and kickoff |
| 01 | Requirements & System Architecture | M00 | M01: approved PRS, traceability baseline, boundaries, technology decisions and ADRs |
| 02 | Audit, GRC & AI Methodology | M01 | M02: validated risk scales, audit/evidence taxonomy, regulatory applicability sources, financial methodology |
| 03 | Data Model & Synthetic Healthcare Lab | M02 | M03: schema, migrations, data dictionary, synthetic fixtures and integrity tests |
| 04 | Shared GRC & Unified Control Framework | M03 | M04: functional shared inventory, risk, UCF, applicability and integrity services for first slice |
| 05 | Automated Audit Engine & Evidence | M04 | M05: executable initial checks, provenance, hashes, findings and traceability |
| 06 | S01 — Identity Security Audit | M05 | M06: first complete end-to-end audit, treatment, retest and report with evidence |
| 07 | S02 — Operational Resilience & Financial Risk | M06 | M07: recovery checks, financial formulas and three sensitivities verified; care impact separate |
| 08 | S03 — AI Security & Governance | M07 | M08: AI-002 assessment, isolated local model, golden dataset, adversarial evaluation, oversight and assistant review |
| 09 | Risk Treatment, API, Dashboard & Reporting | M08 | M09: integrated three scenarios, complete required catalogue/check targets, API/dashboard, regulatory/audit reporting and treatment |
| 10 | Validation, Documentation & Release | M09 | M10: all AC-01–16 verified, clean installation, security/licence review, interview preparation, Owner release acceptance and tag |

Dependencies are baseline gate sequencing, not a prohibition on earlier bounded research or prototypes. Each phase is decomposed into executable steps and acceptance criteria before implementation. Detailed step count remains TBD; no artificial fixed count. Any material resequencing or scope change requires Owner approval.

## 2. Vertical slice and expansion

RD-004 selects S01 first: synthetic asset/process and IAM fixture → control test → evidence → finding/control mapping → risk → treatment/retest → audit report. Build minimal common capabilities in Phases 03–05, not the entire final catalogue before integration. Validate this slice at M06. Expand to S02/S03 and complete release catalogue targets by M09; verify all final gates at M10. This resolves the inherited roadmap tension between full catalogue targets at early steps and vertical-slice-first delivery without reducing release scope. Third-party assessment remains transversal. No requirement is waived by deferring its full implementation to a later milestone.

## 3. Release gate allocation

| Charter gate | Primary implementation/verification phases |
|---|---|
| AC-01 | 03, 04, 09 |
| AC-02–04 | 02, 04, 06–09 |
| AC-05 | 06–09 |
| AC-06–07 | 03, 08 |
| AC-08 | 05–09 |
| AC-09 | 02, 04, 09 |
| AC-10 | 06–09 |
| AC-11 | 05–09 |
| AC-12 | 08 |
| AC-13 | 02, 07 |
| AC-14 | 01, 09 |
| AC-15–16 | Continuous, final 10 |

This allocation is a planning mapping, not a completed Requirements Traceability Matrix. Every release gate is finally reviewed at M10.

## 4. Preliminary effort model

| Phase | Low hours | High hours |
|---|---:|---:|
| 01 | 20 | 30 |
| 02 | 25 | 40 |
| 03 | 25 | 40 |
| 04 | 35 | 50 |
| 05 | 30 | 45 |
| 06 | 15 | 25 |
| 07 | 25 | 40 |
| 08 | 40 | 60 |
| 09 | 35 | 50 |
| 10 | 25 | 40 |
| Total | 275 | 420 |

Indicative scenario: 6 hours/day, 7 days/week (42 h/week), 10% contingency. Total 302.5–462 hours (rounded 303–462); 7.2–11 weeks or approximately 51–77 working days at that capacity. This is a scenario, not confirmed sustainable availability or a delivery commitment. Alternative 5 h/day, 7 days/week with 15% contingency: 316.25–483 hours, approximately 9.0–13.8 weeks. Excludes already completed Phase 0, other projects and unplanned interruptions. Historical 96–140 hour estimate is obsolete. Re-estimate after Phases 1–2 and a minimum technical prototype; track actual effort and remaining work, especially AI feasibility and regulatory research. No calendar release date committed.

## 5. Execution and acceptance

Before a phase: confirm dependencies, scope, deliverables and measurable acceptance criteria. For each step: inspect, design, obtain approval for significant decisions, implement, review, test, document and obtain required Owner Acceptance. Use issue/ADR/commit/PR traceability and evidence provenance; distinguish proposed, approved, implemented, tested and validated. Never count unexecuted tests as passed. Use proportional governance for auxiliary tools and detailed verification for architecture, security and core logic. Preserve accepted exceptions and open findings. Update PMO at phase/step closure; record meaningful-day Development Journal. Technical interview preparation runs throughout, with final open-ended defence in Phase 10.

## 6. Phase 1 entry and outstanding actions

M00 acceptance required before implementation. Phase 1 establishes PRS, RTM, domain boundaries, stakeholders, architecture alternatives, technology ADRs, package layout, local API/security design and AI-002 workflow decision with Phase 2. Carry forward ENV-F001–003, deferred EditorConfig/YAML/ruleset tests, CI/signing, host/extension assurance and Codex limitations; prioritise by risk and dependency before affected workloads. Continue remains unused until reviewed. Formal ADRs for prior workspace/editor decisions remain outstanding. Prior projects' closure has not been independently established; kickoff was authorised by Owner. No release or compliance claim is implied by Phase 0 acceptance.
