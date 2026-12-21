# Requirements Extraction & Source Mapping Review — Step 1.2 / WP-01

| Attribute | Value |
|---|---|
| Document ID | REQ-SRC-001 (proposed) |
| Version | 0.1 — candidate for Owner Review |
| Date | 2026-12-21 |
| Project | CyberRisk & AI Audit Intelligence Platform |
| Project Owner | Pedro Lamas |
| Target release | V1.0 |
| Phase / Step / work package | Phase 1 / Step 1.2 / WP-01 |
| Review base | [f92fa229cc7a48c23505c2cbdb3463938adbe6d9](https://github.com/pmclamas/cyberrisk-ai-audit/commit/f92fa229cc7a48c23505c2cbdb3463938adbe6d9) |
| Status | Intermediate dispositions Owner approved; documentary candidate verified locally; final documentary review and integration pending |
| Technical scope | Source extraction and documentary validation only; no PRS, RTM, application implementation or definitive architecture/stack |

## 1. Authority and method

On 2026-12-21 the Owner approved the Step 1.2 Execution Plan Revision 1.1 dated 2026-12-17, WP-01–05, AC-S1.2-01–10 and the incorporation of Findings 01–03. The Owner then approved the intermediate dispositions SM-001–006 in the project conversation and authorised WP-01 consolidation and documentary verification. No GitHub publication, commit, PR merge, WP-02 activity or Step 1.3 entry is implied. Final Step 1.2 acceptance remains separate.

The source of truth is the approved Charter and recorded Owner decisions, followed by the Roadmap and the requirements plan. The inventory is an independent decomposition of Charter obligations, not a normative replacement for the Charter. Read complete source clauses, including conditions, exclusions and exact quantities, in both directions. Do not equate group presence with requirement coverage. The taxonomy below is a provisional derivation guide, not a set of allocated requirement identifiers.

| Source | Version / revision | Role in derivation |
|---|---|---|
| [Master Project Charter](../governance/master-project-charter.md) | GOV-CHARTER-001 v2.1 | Binding mission, product scope, boundaries, deliverables and AC-01–16. |
| [Development Roadmap](../governance/development-roadmap.md) | GOV-ROADMAP-001 v1.0 | Phase boundaries, sequencing, dependencies and gate allocation. |
| [Requirements Engineering Plan](requirements-engineering-plan.md) | REQ-PLAN-001 v1.1 | Requirement taxonomy, required fields, traceability, quality and change rules. |
| [Baseline Reconciliation Register](baseline-reconciliation-register.md) | REQ-BASE-001 v1.0 | BR-001–007 context, approved dispositions and open limitations. |
| [Coverage review](coverage-review.md) and [inventory](coverage-inventory.csv) | PR #16 baseline with candidate WP-01 amendment | Independent source occurrences, denominator and review methodology. |
| [S01 walkthrough](s01-early-validation.md) | PR #18 | Synthetic audit evidence path and early documentary challenge, not product proof. |
| [AGENTS.md](../../AGENTS.md), [Contributing](../../CONTRIBUTING.md), [Security](../../SECURITY.md) | Pinned review base | Engineering, execution, security and privacy constraints. |
| [Repository governance](../governance/repository-governance.md) and [security baseline](../governance/repository-security-baseline.md) | v1.0 | Change control and recorded repository assurance. |
| [Environment baseline](../development/environment-baseline.md) and [validation](../development/environment-validation.md) | v1.0 | Historical workstation evidence and dependency triggers, not product features. |
| [Project state](../../PROJECT_STATE.md) | Review-base handover 2026-12-17; candidate dated 2026-12-21 | Accepted work and continuity; do not infer implementation from a handover. |

## 2. Source inventory reconciliation

The original inventory contains 402 distinct point IDs in 47 groups across six views. The candidate contains 403 distinct point IDs in the same 47 groups: 392 unchanged points, 10 clarified points, one added point, zero removed points, zero renamed IDs. The new point isolates a source exclusion that could otherwise be omitted even with complete gate links. No product scope, Charter wording, release gate ID, methodology baseline or candidate-stack decision changes.

| View | Charter section(s) | Groups | Original | Candidate |
|---|---|---:|---:|---:|
| AC | §11 | 16 | 78 | 78 |
| DEL | §10 | 4 | 52 | 52 |
| MOD | §3 | 7 | 41 | 41 |
| CAP | §3 | 7 | 39 | 39 |
| SCN | §4 | 3 | 61 | 62 |
| RULE | §§1–2, 5–9, 11 | 10 | 131 | 131 |

The family denominators are independent. Identical short descriptions can be legitimate source occurrences (e.g. PDF export, auditor views, UCF). Preserve both references; derive one reusable product requirement where the complete semantics permit it. The candidate denominator is subject to final review and controlled integration. No PRS records exist, so no planned or approved coverage result is asserted.

### 2.1 Release gate source mapping

All AC-01–16 remain final release obligations, not completed engineering acceptance criteria. Phase allocations are inherited from Roadmap §3; all gates are finally assessed at M10.

| Source group (Charter §11) | Points | Focus for later derivation |
|---|---:|---|
| AC-01 | 3 | Processes and assets minimums; 30–40 asset target, three AI systems included in total. |
| AC-02 | 3 | Distinct risks, AI subset and AI-002 subset nested within AI risk population. |
| AC-03 | 2 | Distinct controls and AI control subset; not one test per control. |
| AC-04 | 5 | UCF outcomes, AI subset, distinct valid pair minimum and source/version evidence; engineering RTM links excluded. |
| AC-05 | 5 | Treatment actions, AI subset, ownership, dates and simulated decisions. |
| AC-06 | 6 | Inventory three AI systems, one deep AI-002 assessment and two screenings. |
| AC-07 | 3 | AI-002 applicability, oversight and simulated decision. |
| AC-08 | 3 | Evidence or explicit absence for each assessed control; finding integrity and provenance. |
| AC-09 | 4 | UCF, NIS2 report, separate DORA benchmark and Internal Audit Report. |
| AC-10 | 9 | S01–S03 deep demonstration, traceability and retests for each. |
| AC-11 | 4 | At least twelve deterministic checks across scenarios, fixtures and expected results; CAP-AUDIT adds domain breadth. |
| AC-12 | 5 | Isolated local S03 LLM, synthetic adversarial tests, golden dataset and evaluated assistant; feasibility pending. |
| AC-13 | 8 | Deterministic S02 scenarios and parameters, three sensitivities, distinct billing/delay/loss/costs, formula audit. |
| AC-14 | 7 | Named reference interfaces/database; CSV, PDF and JSON each with simulation notice; KPI reconciliation. |
| AC-15 | 5 | Tests pass; 80% GRC domain-logic line coverage including AI and finance; reproducibility. |
| AC-16 | 6 | Clean install, English docs, no secrets/real data, licence check and versioned release. |

### 2.2 Deliverable source mapping

| Source group (Charter §10) | Points | Focus for later derivation |
|---|---:|---|
| DEL-GRC | 20 | Organisation profile, audit scope/methodology, inventory, registers, UCF/mappings/applicability, illustrative SoA, evidence, gap/treatment, reports, NIS2, separate DORA and limited third-party assessment. |
| DEL-AI | 8 | AI-002 assessment, governance/oversight, workflow applicability, simulated decision, dataset, evaluation and assistant review. |
| DEL-FIN | 8 | Assumptions register, S02 disruption/exposure, affected/delayed/recoverable/permanent/cost sensitivity outputs. |
| DEL-ENG | 16 | Local API/dashboard/database reference, fixtures/engine, tests/coverage/setup, scripts, diagrams, ADRs, README, dictionary, source register, tag and defence case study. |

Do not require one physical artefact for each source point. Do not omit a deliverable merely because it has no independent numbered gate. Engineering deliverables and process constraints need traceable inspection evidence appropriate to their nature.

### 2.3 Functional module source mapping

| Source group (Charter §3) | Points | Focus for later derivation |
|---|---:|---|
| MOD-M01 | 6 | Asset/process/AI inventory, owners, dependencies, criticality. FR/DAT. |
| MOD-M02 | 4 | Inherent/current/target residual risk and impact dimensions. FR/DAT. |
| MOD-M03 | 4 | Controls, references, applicability and many-to-many mappings. FR/DAT. |
| MOD-M04 | 5 | Design and effectiveness separately, integrity, findings and exceptions. FR/SEC/DAT. |
| MOD-M05 | 8 | Mitigate/accept/transfer/avoid, ownership, deadlines, retests and decisions. FR/DAT. |
| MOD-M06 | 7 | Auditor/risk/executive views, computed metrics and three exports. FR/NFR/DAT. |
| MOD-M07 | 7 | AI inventory, purposes/flows, risk, oversight, applicability and simulated decisions. FR/SEC/DAT. |

### 2.4 Shared capability source mapping

| Source group (Charter §3) | Points | Focus for later derivation |
|---|---:|---|
| CAP-AUDIT | 6 | Deterministic executable checks, count and IAM/recovery/billing/AI breadth. FR/NFR. |
| CAP-EVIDENCE | 5 | Test-to-evidence-to-finding/risk/control/action chain; SHA-256, timestamps, state/history. SEC/DAT/FR. |
| CAP-EVALUATION | 4 | Small isolated local LLM, synthetic adversarial and golden evaluation. FR/SEC/CON. |
| CAP-ASSISTANT | 5 | Read-only questions, preliminary classification/drafts, citations and human review. FR/SEC/DAT. |
| CAP-FINANCE | 7 | Deterministic affected/delayed/recoverable/permanent/cost/sensitivity scenarios. FR/DAT. |
| CAP-API | 7 | Minimal local REST endpoints for assets, controls, audits, findings, risks, reports. FR/SEC/CON. |
| CAP-DASHBOARD | 5 | Persistent data, auditor/GRC/management views, query-derived charts. FR/NFR/DAT. |

### 2.5 Scenario source mapping

| Source group (Charter §4) | Points | Focus for later derivation |
|---|---:|---|
| SCN-S01 | 20 | EHR/PACS/administrative scope; synthetic identity inputs; configuration evidence, findings, separate impacts, mappings, remediation/retests; explicit causality; no inferred compromise; first slice. |
| SCN-S02 | 20 | Simulated unavailability, dependencies, backup/recovery/RTO/RPO, billing/cost inputs; resilience, care and financial outputs; treatment; no monetised clinical harm; limited supplier assessment with explicit no-fourth-scenario boundary. |
| SCN-S03 | 22 | AI-001/003 screening only, deep AI-002, workflow-level purposes/flows/controls/risks/applicability without adopting D-006; synthetic security evaluation, governance and limitations, model supply chain. |

Candidate checks in S01/S02 illustrate behaviour but are not a selected exhaustive test catalogue. S03 executable evaluation remains within the approved synthetic administrative boundary and excludes clinical execution. D-006 is an inherited proposal; do not derive a mandatory two-workflow architecture from it.

### 2.6 Cross-cutting source mapping

| Source group | Charter | Points | Focus for later derivation |
|---|---|---:|---|
| RULE-SCOPE | §1 | 27 | Sector-neutral, synthetic-only, authorised lab, excluded production/clinical scope, no false assurance, provenance, independent impacts, AI suggestions/read-only/human oversight, FOSS. |
| RULE-MHG | §2 | 5 | Fictional profile, services, systems, stakeholders, simulated approvals. |
| RULE-AUDIT | §5 | 13 | Workflow, review, separate check/implementation/assessment/remediation states, inconclusive evidence, ordinal matrix and evidence-backed residual risk. |
| RULE-UCF | §5 | 8 | Versioned identities, mapping types and rationale/source/review; non-equivalence, coverage versus assessment, distinct unassessed/not applicable, DORA benchmark. |
| RULE-EVIDENCE | §5 | 15 | Evidence IDs, metadata, source/time/hash/path/version/simulation/finding references, integrity limits, absence/history. |
| RULE-FINANCE | §6 | 17 | Inputs, shares and non-overlap, formula/units/rounding, EUR, scenarios, source/limits, no Monte Carlo without approval, no duplicate loss. |
| RULE-AI | §7 | 19 | Code and weight licensing, feasibility, document/tool threat tests, golden cases/denominators, authorised read-only evidence, suggested outputs with rationale/limitations/corrections, roles/changes/decisions/classification. |
| RULE-SOURCES | §8 | 15 | Conditional applicability and reference categories, source register, primary-source revalidation including transitional regimes, lawful use of ISO, illustrative SoA. |
| RULE-DATA | §9 | 9 | No mandatory paid/cloud services, explicit relationships, history, no orphan evidence, reproducibility, transactions, synthetic marker, data-derived KPIs. |
| RULE-CONTROLS | §11 | 3 | AI subsets, explicit state/mapping/rationale for non-automated controls, catalogue distinct from the three deep scenarios. |

Charter §§12–14 and Roadmap §1–6 govern sequence, decision authority and deferred work, not extra product point IDs. The approved engineering principles (Security and Privacy by Design, least privilege, secure configuration, input validation, dependency management and controlled changes) also guide future SEC/NFR/CON requirements and architecture; do not pretend historical workstation checks are product features. No enterprise authentication does not imply absence of local authorisation boundaries. Simulated stakeholder roles do not mandate enterprise identity or access management.

## 3. Intermediate Owner Review dispositions

Decision authority: explicit Owner message, 2026-12-21, “WP-01 — Intermediate Owner Review” in the project conversation. The Owner approved the minimum-100 interpretation and the proposed dispositions SM-002–006. The original source documents remain unchanged. The amendment is a proposed exact realisation of those decisions and must be reviewed as a diff.

| ID | Source and affected point(s) | Approved disposition | Candidate treatment |
|---|---|---|---|
| SM-001 | §11 AC-04; AC-04/mappings | At least 100 distinct valid logical UCF requirement/outcome–control pairs; no duplicate credit for historical versions. | Clarify existing point and coverage procedure; preserve AC-04/source and AC-04/version. |
| SM-002 | §4 and §10; SCN-S02/suppliers, SCN-S03/suppliers, DEL-GRC/third-party | Limited assessment transversal to S02/S03; no fourth deep scenario. | Add independent SCN-S02/third-party-boundary; preserve both supplier rows and deliverable. Group ownership is administrative, not a change to transversal scope. |
| SM-003 | §4 S03, §7, AC-06; SCN-S03/screen-001 and screen-003 | Screen AI-001/003 only, AI-002 alone is deep assessed. | Clarify two existing points; do not delete any inventory/screening/assessment obligations. |
| SM-004 | §4 S03, §7–8, §10, D-006; SCN-S03/purpose, flows, controls, risk and applicability | Distinguish workflow-level assessment from the proposed two-workflow design. | Five existing points retain their workflow granularity and explicitly label D-006 pending. No clinical execution. |
| SM-005 | §8; RULE-SOURCES/currency | Revalidate primary sources, editions, dates, exceptions, transitional regimes and concrete applicability. | Clarify existing point; no new regulatory research or conclusion now. |
| SM-006 | §3 M05, §4 S01; SCN-S01/treatment | Preserve the four treatment options without losing S01 remediation and retest. | Clarify existing point; no change to AC-10 or SCN-S01/retest. Initial MFA example still demonstrates mitigation. |

### 3.1 AC-04 count — confirmed interpretation

Use a distinct logical pair comprising one UCF requirement/outcome and one control in the evaluated baseline. Count valid pairs once even if multiple historical versions or repeated records exist. Record source and version evidence for valid relationships. The exact data model, version resolution and detailed validation of mapping rationale/applicability are later design and methodology work; no physical key or database schema is selected. Counting PRS records, source points or engineering trace links is invalid.

| Conceptual input | Count | Count criterion |
|---|---:|---|
| 99 distinct valid pairs | 99 | Below threshold |
| 100 distinct valid pairs | 100 | Meets count |
| 101 distinct valid pairs | 101 | Meets count |
| 99 distinct valid pairs plus duplicate | 99 | Below threshold |
| 99 distinct valid pairs plus historical version of one logical pair | 99 | Below threshold |
| 99 distinct valid pairs plus invalid relationship | 99 | Below threshold |
| 100 distinct valid pairs plus duplicate or historical records | 100 | Meets count |

These are expected product acceptance examples, not executed product tests. The other AC-04 conditions remain mandatory: at least 30 distinct UCF requirements/outcomes including 10 AI and source/version provenance for relationships. No release gate is satisfied by this exercise.

## 4. Deferred decisions and source boundary

| Decision or limitation | Disposition | Dependency / closure condition |
|---|---|---|
| D-006 — AI-002 workflow design | Proposed | Explicit Phase 1–2 approval after purpose, data boundaries and security assessment. |
| Architecture, package naming and runtime stack | Pending | Phase 1 architecture alternatives, trade-offs and Owner-approved ADRs. AC-14 reference remains unless controlled change. |
| Prior workspace/editor ADRs and NL recommendation | Open | Formalise approved decisions without retroactive approval of the recommendation. |
| Evidence taxonomy, freshness, exceptions, closure authority, residual risk reassessment | Deferred | Phase 2 methodology review; treat S01 example semantics as working conventions until then. |
| Risk scoring aggregation and clinical escalation | Deferred | Phase 2 validated methodology; no automatic reduction based on control existence. |
| Regulatory applicability, versions, transitional regimes, lawful ISO content | Deferred | Phase 2 primary-source assessment, revalidation before release; no legal compliance claim. |
| Financial method/formulas and thresholds | Deferred | Phase 2 definitions and Phase 7 formula/units/rounding validation. |
| Physical data model | Deferred | Phase 3 schema and integrity verification. |
| AC-12 model feasibility, code and weight licences | Pending | Separate authorisation of any early experiment; Phase 8 model/evaluation proof. |
| ENV-F001–003 and deferred engineering assurance | Open | Review before affected workload; no change to host or security configuration. |
| PRS, RTM and product verification | Not started in WP-01 | WP-02–05 and Step 1.3 after the relevant approval; all release gates assessed at M10. |

## 5. Documentary validation and reproducibility

Validation was performed in an isolated local review directory containing only relevant copies from the authorised GitHub revision and the candidate changes. It was not a full repository checkout, GitHub Actions run or product test. No package installation, network/model execution or runtime selection. The approved source Charter is byte-identical.

- Review-base Charter SHA-256: `d3b2c3d3be639c61b63f097405a591ae29f80dce09e2e36f9f60f2daf85f2307`.
- Review-base inventory SHA-256: `af8700e1007172cf25291fe189e3f30c696d264be4a5e59b2cc80d364f26e3a3`.
- Candidate inventory SHA-256: `e33281af19310a0b78219c0672d71c2636541227dd61b32aad6757ed15dad5da`.

```sh
python3 -B scripts/validation/check_requirements_coverage.py --inventory-only
python3 -B -m unittest discover -s scripts/validation -p 'test_*.py' -v
```

| Executed check | Observed result |
|---|---|
| Inventory-only candidate check | Exit 0; NOT_ASSESSED (inventory only). |
| Coverage documentary tests | 24 passed, including independent fourth-scenario exclusion omission and 403 single-point omission subtests. |
| S01 walkthrough tests | 12 passed. |
| Combined test suite | 36 passed; exit 0. |
| Review-base Git blob hashes | 19/19 relevant fetched files matched the GitHub blob identifiers. |
| Exact candidate scope | 6 paths only; all 402 original point IDs retained; 403 distinct IDs; all 403 section associations valid. |
| File formatting | 6/6 changed files UTF-8, LF, final newline and no trailing whitespace. |
| Markdown structure | 33 local relative links resolved; 21 pipe tables had consistent columns. |
| PRS coverage / product tests / release gates | NOT_ASSESSED / NOT_TESTED / not validated. |

The auxiliary validator changes only its inventory digest pin. The regression suite changes the SCN expected denominator and adds one targeted documentary test. Its synthetic records do not constitute product requirements or Owner approvals. The new test removes both the fourth-scenario exclusion link and its synthetic target; all 16 AC groups remain complete but the S02 group becomes incomplete. This demonstrates that gate links alone cannot protect the scope boundary.

## 6. Candidate change set and acceptance boundary

| Repository path | Candidate purpose |
|---|---|
| docs/requirements/source-mapping-review.md | New review record, source mapping, decisions, evidence and open limitations. |
| docs/requirements/coverage-inventory.csv | 10 clarified rows, 1 new source point, no removed or renamed points. |
| docs/requirements/coverage-review.md | Candidate denominator and approved AC-04 interpretation; independent scope-exclusion example. |
| scripts/validation/check_requirements_coverage.py | Update only the inventory pin; no change in review algorithm. |
| scripts/validation/test_requirements_coverage.py | Update expected SCN size 61 to 62 and add one targeted synthetic omission regression. |
| PROJECT_STATE.md | Dated continuity note reflecting the explicit revised planning and intermediate decision; no premature closure. |

The proposed document ID and placement of the added transversal point under SCN-S02 are engineering recommendations, not new product scope. The historical Roadmap, Charter, REQ-PLAN-001 v1.1, REQ-BASE-001 and S01 example remain unchanged. No requirement IDs have been assigned. Actual coverage remains unassessed. The exact candidate must be reviewed and authorised for GitHub Flow; no issue, branch, commit or PR was created in this session. Final Owner Approval of the document content and subsequent merge authorisation are separate. Keep WP-01 and Step 1.2 open until their applicable acceptance decisions; do not start WP-02 until directed. At integration verify the exact reviewed diff and commit, and reconcile PMO/handover records without erasing history.
