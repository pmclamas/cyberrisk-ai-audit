# CyberRisk & AI Audit Intelligence Platform — Master Project Charter

| Field | Value |
|---|---|
| Document ID | GOV-CHARTER-001 |
| Version | 2.1 |
| Date | 2026-12-11 |
| Owner | Pedro Lamas |
| Status | Approved by the Owner and integrated on 2026-12-11 via [PR #10](https://github.com/pmclamas/cyberrisk-ai-audit/pull/10) |
| Status review | 2026-12-14 · [Project state](../../PROJECT_STATE.md) |
| Target release | v1.0.0 |
| Predecessor | Master Project Charter v2.0-draft, 2026-12-01 |
| Reference organisation | Meridian Healthcare Group (MHG), fictional |
| Repository | [pmclamas/cyberrisk-ai-audit](https://github.com/pmclamas/cyberrisk-ai-audit) |
| License | Apache-2.0 |

## 1. Mission and boundaries

Design and develop a defensible, open-source, evidence-first cybersecurity and AI audit platform that maps technical control findings to governance requirements, documented risk decisions and transparent financial loss scenarios, demonstrated in a fictional European healthcare organisation. The product demonstrates cybersecurity audit, GRC, security engineering, AI security, AI governance and risk analytics through reproducible software and documentation. It is not a certification, legal opinion, clinical validation, independent professional audit or production authorisation.

One sector-neutral platform, one healthcare reference implementation (historically Healthcare GRC Lab). No real patient records, credentials, confidential information, operational clinical inference or production integrations. Use exclusively synthetic fixtures and explicitly authorised controlled laboratories. No real ransomware execution. No public production deployment, enterprise authentication, multi-tenancy, microservices or real connectors in V1.0.

Evidence precedes conclusions; missing evidence cannot justify a favourable finding. Separate control implementation, effectiveness and legal compliance. Preserve provenance, versions, reproducibility and review history. Ordinal risk scores are neither probabilities nor monetary losses. Patient safety and continuity of care are assessed independently of financial impact. AI outputs are untrusted suggestions, never autonomous approvals or evidence modifications. Product dependencies must be free and open-source, including review of model code and weight licences; commercial development assistance must not become a runtime dependency.

## 2. Reference organisation

MHG replaces the historical Hospital Europeu de Santa Helena (HESH) under DEC-001 (2026-12-08). The name change does not expand scope. Retain the synthetic Portuguese private general hospital profile: 300 beds, approximately 1,200 staff, emergency department, ICU, operating theatre, imaging, laboratory and administration. Reference systems: EHR, PACS, LIS, ERP/billing, IAM/Active Directory, endpoints, connected medical devices, networks, cloud and ICT suppliers.

Simulated stakeholders: executive management, CISO/IT Security Manager, Clinical Safety Lead, DPO, AI System Owner, Billing/Finance Owner, Procurement/Vendor Manager and Internal Auditor. Their approval records are simulated, not independent professional validation.

## 3. Functional scope

| ID | Module | Responsibility |
|---|---|---|
| M01 | Asset & Business Process Inventory | Assets, processes, owners, dependencies, criticality and AI systems |
| M02 | Cyber & AI Risk Assessment | Inherent, current residual and target residual risks; multidimensional impact |
| M03 | Controls & Compliance / UCF | Control catalogue, normative references, applicability and many-to-many mappings |
| M04 | Gap Analysis & Evidence | Design and effectiveness assessment, evidence integrity, findings and exceptions |
| M05 | Risk Treatment | Mitigate, accept, transfer or avoid; owners, deadlines, retests and decisions |
| M06 | Executive Dashboard & Reporting | Auditor, risk and executive views; calculated metrics; PDF/CSV/JSON exports |
| M07 | AI Governance & Risk | AI inventory, purposes, data flows, risks, oversight, applicability and simulated decisions |

| Shared capability | V1.0 scope |
|---|---|
| Automated Audit Engine | At least 12 executable deterministic checks across IAM, recovery, billing and AI controls |
| Evidence & Findings Service | Test–Evidence–Finding–Risk–Control–Action traceability, SHA-256, timestamps, state and history |
| AI Security Evaluation | One small isolated local LLM, synthetic adversarial tests and golden dataset |
| AI Audit Assistant | Read-only questions, preliminary classification and draft suggestions with evidence references and human review |
| Financial Risk Engine | Deterministic affected billing, delayed/recoverable revenue, permanent loss, recovery costs and sensitivity scenarios |
| REST API | Minimal local asset, control, audit, finding, risk and report endpoints |
| Dashboard | Persistent data, auditor/GRC/management views, query-derived charts |

The modular monolith is the candidate architectural baseline; final stack and architecture decisions require Phase 1 assessment (RD-005). FastAPI, Streamlit and SQLite remain the named reference implementation in AC-14, not an already implemented or independently approved stack. Any substitution affecting that gate requires documented change control.

## 4. Audit scenarios

### S01 — Privileged Identity Compromise / IAM Control Failure

Audit privileged access to EHR/PACS and administrative systems. Inputs: synthetic users, roles, memberships, privileged accounts, MFA status, access reviews, authentication events and IAM policy. Candidate checks: missing privileged MFA, excessive permissions, expired reviews, missing audit trails and role-incompatible access. Outputs: configuration evidence, findings, confidentiality/integrity/continuity risks, mappings, remediation and retests. A control failure does not establish a real compromise. Financial effects require explicit causality; avoid double counting with S02. S01 is the first end-to-end vertical slice (RD-004).

### S02 — Ransomware / Service Disruption, Billing & Revenue Exposure

Simulate unavailability, not malware execution. Inputs: EHR/PACS/ERP dependencies, availability, backup failures, recovery tests, RTO/RPO, daily billing volumes, queues and extraordinary costs. Candidate checks: absent recovery evidence, missed RTO/RPO, unretested backups, single points of failure and delayed billing reconciliation. Outputs: resilience findings, care continuity impacts, affected billing, delay/loss/cost scenarios and treatment. Never monetise clinical harm or patient lives.

### S03 — AI-002: Application Security, Governance & Financial Integrity

Inventory AI-001 Medical Imaging AI and AI-003 Demand Forecasting AI for preliminary screening; deeply assess AI-002 Generative Documentation Assistant. The inherited proposal D-006 remains pending: one platform with separate clinical documentation draft (documentary GRC only, no clinical execution or therapeutic decision) and executable synthetic administrative billing documentation workflows. Assess intended purposes, data flows, controls, risk and regulatory applicability separately. Test prompt injection, classification contamination, synthetic-data leakage, output validation and human approval in the administrative workflow. Outputs: AI risk register, AI-002 assessment, technical evaluation and metrics, AI Act applicability, oversight policy and simulated deployment decision. Limited tests do not establish clinical safety, absence of bias or legal compliance.

Third-party risk remains transversal to S02 and S03 (clinical software, cloud/backup, model suppliers and updates). Deliver a limited synthetic Third-Party Risk Assessment; no fourth deep scenario.

## 5. Audit, GRC and evidence methodology

Audit scope/objectives → inventory → control and regulatory applicability → test definition/execution → evidence and integrity metadata → finding and simulated auditor review → risk and impact dimensions → financial scenario where applicable → treatment/owner/deadline/decision → retest → audit and executive reports.

Separate check execution (`pass`, `fail`, `not_run`, `error`), control implementation (`implemented`, `partial`, `missing`, `unknown`), requirement assessment (`compliant`, `partially_compliant`, `non_compliant`, `not_assessed`, `not_applicable`) and remediation state. Define inconclusive evidence explicitly in Phase 2; no isolated passing test establishes compliance.

Use a documented ordinal 5×5 likelihood/impact matrix with separate patient safety, continuity of care, confidentiality/privacy, integrity, legal/regulatory and financial impacts. Record inherent risk, current residual risk supported by existing control evidence and conditional target residual risk. Maximum-impact aggregation and clinical escalation thresholds remain subject to Phase 2 validation. Do not automatically reduce scores because a control exists.

UCF: distinct versioned controls, requirements, framework versions and mappings; many-to-many mapping types `direct`, `partial`, `thematic`, with source, version, rationale and review. Mapping is not equivalence. Distinguish assessment coverage, results among applicable assessed requirements, unassessed and not applicable items. DORA is a separate voluntary resilience benchmark for this reference case, not an assumed hospital obligation.

Evidence fields: `evidence_id`, `audit_run_id`, `control_id`, `test_id`, `source_type`, `collected_at`, `sha256`, `original_path`, `dataset_version`, `metadata`, `simulation_flag`, and finding links. Hashes detect content changes against a trusted reference, not truth of origin. Preserve missing-evidence state, historical assessments and traceability.

## 6. Financial Risk Engine

Use deterministic scenarios before any Monte Carlo extension. Inputs include `daily_processed_revenue`, `outage_days`, `affected_billing_volume`, `recovery_share`, `permanent_loss_share`, `recovery_costs` and `extraordinary_operating_costs`. Define mutually consistent shares and non-overlapping cost categories; validate formulas, units and rounding in Phases 2 and 7. Do not equate delayed billing with permanent loss. Example: EUR 150,000/day × 3 days = EUR 450,000 affected billing; assumed 5% permanent loss = EUR 22,500 before additional costs. This is illustrative synthetic arithmetic, not sector data. Outputs: EUR, parameters, calculation method, optimistic/central/pessimistic sensitivities, sources and limitations. Monte Carlo only after justified distributions and separately approved scope. No duplicate loss across S01/S02.

## 7. AI security and governance

Local isolated small model; Ollama is a candidate runtime. Review code/weight licences and workstation feasibility. Controlled tests cover prompt injection, instructions embedded in documents, synthetic-data disclosure, tool authorisation, output validation and human approval. Golden dataset includes positive, negative and adversarial cases, expected behaviours and explicit metric denominators. No invented hallucination rates. The audit assistant accesses only authorised read-only evidence and returns structured `suggested` outputs with `evidence_id`, rationale and limitations; humans review and correct. Record intended purpose, provider/deployer roles, changes, oversight, evaluation results, uncertainty and simulated deployment/suspension decisions. AI-001/003 screening only; assess legal classification by purpose/workflow, not GRC score.

## 8. Regulatory and standards reference scope

| Reference | Role and category |
|---|---|
| NIS2 and Portuguese RJC (DL 125/2025; Regulation 756/2026, historical references) | Legal applicability assessment, governance, incident reporting, supply chain and gap analysis |
| GDPR | Conditional legal assessment of processing, privacy/security and DPIA screening |
| EU AI Act | Legal applicability by system/workflow, intended purpose, roles, classification and transitional dates |
| NIST CSF 2.0 | Public cybersecurity framework |
| NIST AI RMF 1.0 and NIST AI 600-1 | Public AI risk and GenAI guidance |
| OWASP LLM Top 10 | Technical taxonomy and test reference |
| ISO/IEC 27001, 27002, 27005 | ISMS, controls and risk standards/guidance |
| ISO 27799 | Healthcare information security standard |
| ISO/IEC 42001 and 23894 | AI governance and risk standards/guidance |
| ISO 22301 | Business continuity reference |
| DORA (EU 2022/2554) | Separate voluntary operational resilience benchmark |

Historical v2.0 source notes reported Portuguese RJC entry into force 2026-04-03 and AI Act consolidated text dated 2026-07-27 with certain Annex III/Annex I high-risk dates 2027-12-02 and 2028-08-02. These are inherited research observations, not newly verified legal conclusions. Revalidate primary texts, editions, dates, exceptions, transitional regimes and concrete applicability in Phase 2 and before release. Maintain versioned source register. Use only legitimately accessible/licensed ISO content; no unauthorised reproduction. SoA is illustrative for selected controls, not certification-grade.

Source starting points inherited from v2.0: [CNCS FAQ](https://www.cncs.gov.pt/pt/perguntas-frequentes/), [CNCS minimum measures](https://www.cncs.gov.pt/pt/regulamento-do-regime-juridico/medidas-minimas-de-ciberseguranca/), [AI Act historical consolidated text](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng), [DORA](https://eur-lex.europa.eu/eli/reg/2022/2554/oj), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), [NIST CSF](https://www.nist.gov/cyberframework).

## 9. Candidate architecture and data model

```text
Synthetic MHG lab (IAM / EHR / PACS / recovery / billing / AI fixtures)
  -> Audit Orchestrator + deterministic checks
  -> Evidence & Findings (SHA-256)
  -> Shared GRC / UCF / Risk Register
  -> AI assessment + read-only assistant / financial scenarios / treatment + retests
  -> Persistent storage + versioned artefacts
  -> Local API + dashboard -> audit / GRC / executive reports
```

Candidate stack: Python, SQLAlchemy, Alembic, SQLite, FastAPI, Streamlit, Pandas/NumPy, Plotly, Pytest, Ollama, Docker Compose, Markdown and MkDocs. Assess necessity, licence, security, compatibility, resource consumption and maintainability in Phase 1. Package naming `src/cyberrisk` is proposed, not selected. No mandatory paid services or cloud.

Candidate entities: `organizations`, `processes`, `assets`, `ai_systems`, `ai_workflows`, `audit_engagements`, `audit_tests`, `test_runs`, `evidence`, `findings`, `risks`, `controls`, `frameworks`, `requirements`, `control_mappings`, `control_assessments`, `treatment_actions`, `financial_assessments`, `ai_evaluations`, `deployment_decisions`, `audit_events`, `report_exports`. Require explicit relationships, audited or immutable assessment versions, no orphan evidence, reproducible quantitative outputs, controlled transactions, synthetic flag and no hardcoded dashboard KPIs. Formal schema pending Phase 3.

## 10. V1.0 deliverables

**GRC and audit:** Organisation Profile; Audit Scope & Methodology; Asset & AI Inventory; Cyber/AI Risk Register; UCF & Multi-Framework Mapping Matrix; Regulatory Applicability Matrix; illustrative SoA; Control Assessment & Evidence Register; Gap Analysis; Remediation Tracker; Internal Audit Report; NIS2 Assessment; separate DORA-aligned Resilience Benchmark; limited Third-Party Risk Assessment; Executive Risk Report.

**AI:** AI-002 Risk Assessment; AI Governance & Human Oversight Policy; AI Act applicability by workflow; simulated AI deployment decision; local evaluation dataset; AI Security Evaluation Report; AI Auditor Assistant Evaluation.

**Finance:** Financial Assumptions Register; S02 billing disruption and revenue exposure report; sensitivity scenarios distinguishing affected billing, delay, recoverable revenue, permanent loss and response costs.

**Engineering:** local API and dashboard; SQLite database reference; fixtures; audit engine; tests, coverage and reproducible setup; scripts, architectural diagrams, ADRs, English README, data dictionary, source/version register, release tag and CV/interview case study.

## 11. Release acceptance gates (preserved from v2.0)

| ID | Criterion | Origin |
|---|---|---|
| AC-01 | At least 6 processes and 30 assets (target 30–40), including 3 AI systems | v1.1 preserved |
| AC-02 | At least 30 distinct risk scenarios, including 8 AI risks and 6 relating to AI-002 | v1.1 preserved |
| AC-03 | At least 50 distinct controls, including 10 AI controls | D-002 preserved |
| AC-04 | At least 30 distinct requirements/outcomes, including 10 AI, and 100 requirement–control relationships with source and version | D-002 preserved |
| AC-05 | At least 15 treatment actions, including 5 AI; owners, dates and simulated decisions | v1.1 preserved |
| AC-06 | AI-001/002/003 inventoried; deep AI-002 assessment and two screenings | D-001 preserved |
| AC-07 | AI-002 regulatory applicability, human oversight and simulated deployment decision documented | D-001 preserved |
| AC-08 | Evidence or explicit absence for each assessed control; findings with integrity and provenance | v1.1 preserved/extended |
| AC-09 | UCF, NIS2 report, separate DORA benchmark and Internal Audit Report | D-002 preserved |
| AC-10 | Three deep scenarios S01–S03, end-to-end traceability and retests | Selected blueprint replaces four cases |
| AC-11 | At least 12 automated checks across scenarios, with fixtures and expected results | Selected blueprint |
| AC-12 | S03 isolated local LLM execution, synthetic adversarial tests, golden dataset and audit assistant evaluation | Selected blueprint |
| AC-13 | S02 deterministic financial calculations, parameters, three sensitivities, affected/delayed/lost revenue and costs distinguished, formula audit | Selected blueprint |
| AC-14 | Functional FastAPI + Streamlit; KPIs reconciled with SQLite; CSV/PDF/JSON with simulation notice | v1.1 + blueprint |
| AC-15 | All tests pass; at least 80% line coverage of GRC domain logic including AI and finance paths; reproducible results | v1.1 extended |
| AC-16 | Clean installation, English documentation, no secrets/real data, licence check and versioned v1.0 release | v1.1 preserved/extended |

AI subsets count within overall totals. Fifty controls do not imply fifty automated assessments; at least twelve executable checks and explicit assessment state, mapping and rationale for remaining controls. Thirty risks cover the hospital catalogue; three scenarios are deeply demonstrated. These release gates are not the Phase 0 engineering acceptance IDs (AC-041 onward). None of the product release gates is claimed satisfied by kickoff work.

## 12. Governance and roadmap

See [Development Roadmap](development-roadmap.md). Phase 0 precedes ten development phases; S01 is the first vertical slice, then expand common services and all three scenarios before full release targets. Owner retains final authority over scope, architecture, acceptance and release. Use Mentor & Engineer relationship, GitHub Flow, Conventional Commits, protected main and authorised squash merges, [repository governance](repository-governance.md), [security baseline](repository-security-baseline.md) and [AGENTS.md](../../AGENTS.md). English technical artefacts; European Portuguese mentoring. GitHub technical SSOT, PMO governance, Obsidian personal learning. Trace requirements to issues, ADRs, implementation, tests and PRs. Review AI-generated work and report actual evidence. Proportionate assurance for auxiliary tools; rigorous architecture, security and core logic verification. Maintain meaningful-day Development Journal and technical interview preparation. Open findings and deferred tests are not passes.

## 13. Decision history and change control

| ID | Decision | Status |
|---|---|---|
| D-001 | AI governance in shared GRC; three systems, one deep assessment | Preserved approved |
| D-002 | UCF, multi-framework, 50 controls, 100 mappings, NIS2, DORA benchmark and audit report | Preserved approved |
| D-003 | One platform, three deep scenarios instead of four | Preserved selected |
| D-004 | Local AI tests, assistant, deterministic financial scenarios and minimum API in V1 | Preserved selected |
| D-005 | Historical HESH reference and sector-neutral engine | Naming superseded by DEC-001; scope retained |
| D-006 | AI-002 two workflows | Proposed; Phase 1–2 approval pending |
| D-007 | Repository naming | Repository approved and created; package naming pending |
| D-008 | Historical 96–140 hour estimate obsolete | Preserved; re-estimate |
| DEC-001 | Adopt MHG | Owner approved 2026-12-08 |
| RD-001 | Reconcile Charter v2.1 without overwriting v2.0 | Owner approved 2026-12-11 |
| RD-002 | Eleven phases including Phase 0 | Owner approved 2026-12-11 |
| RD-003 | Preserve scenarios, seven modules and release gates | Owner approved 2026-12-11 |
| RD-004 | S01 first vertical slice | Owner approved 2026-12-11 |
| RD-005 | Candidate stack subject to architectural assessment | Owner approved 2026-12-11 |
| RD-006 | Indicative effort; re-estimate after design/prototyping | Owner approved 2026-12-11 |
| RD-007 | Proportionate engineering governance | Owner approved 2026-12-11 |

Historical precedence: Healthcare GRC Lab Charter v1.0 Markdown, v1.1 PDF, selected consolidated blueprint, Master Charter v2.0-draft dated 2026-12-01, then explicit Phase 0 decisions. Historical documents remain unchanged. Version 2.1 is a document revision, not a software release. Scope or acceptance changes require recorded rationale, affected requirements, Owner approval and version history. Final document acceptance and integration are separate from approval of RD-001–007.

## 14. Outstanding decisions and risks

Phase 1: requirements specification and traceability matrix, domain boundaries, architecture/stack, package naming, local API boundaries, AI-002 workflows with Phase 2. Phase 2: risk aggregation and escalation, evidence and assessment taxonomy, applicability/source register, financial thresholds and definitions. Phase 7: validate financial parameters and formula implementation. Phase 8: model licence, runtime feasibility, evaluation protocol. Phase 9: API/dashboard permissions and reporting. Re-estimate after Phases 1–2 and a minimum technical prototype. Preserve risks of scope creep, unavailable/licensed sources, false compliance equivalence, financial error and duplicate losses, unsupported LLM outputs, synthetic evidence misinterpretation and workstation limits. Existing repository/environment/Codex assurance limitations remain in the PMO and development validation report. No claim of production readiness or regulatory compliance.
