# Baseline Reconciliation Register — Phase 1 / Step 1.1

| Attribute | Value |
|---|---|
| Document ID | REQ-BASE-001 |
| Version | 1.0 |
| Date | 2026-12-11 |
| Owner | Pedro Lamas |
| Status | Content accepted and integrated via [PR #12](https://github.com/pmclamas/cyberrisk-ai-audit/pull/12) on 2026-12-11 |
| Step closure | 2026-12-14 · Owner accepted Step 1.1 with recorded limitations · [Project state](../../PROJECT_STATE.md) |
| Repository | `pmclamas/cyberrisk-ai-audit` |
| Reference commit | `23d9e25c63d3b3c69effcfb27f810bc34eed9577` |
| Repository path | `docs/requirements/baseline-reconciliation-register.md` |

## 1. Assessment boundary and evidence

This is a read-only documentary reconciliation. It compares files explicitly fetched at the named GitHub commit with the 2026-12-11 Phase 0 handover and subsequent Owner approvals in the project conversation. It is not a new verification of local workstation configuration, GitHub protection effectiveness, uninspected PMO records or application functionality.

Evidence labels:

- `DOC`: file content retrieved directly from the pinned commit (document content observation, not independent endorsement of every claim inside).
- `OWN`: explicit Owner handover/acceptance communicated in the current project conversation.
- `HIST`: recorded historical test results or observations in repository documents; not rerun by this review.
- `OPEN`: validation or decision still pending.

## 2. Approved operating baseline

Sections 2–6 preserve the pre-integration assessment of 2026-12-11, including the original open actions. See section 7 for subsequent evidence and [Project state](../../PROJECT_STATE.md) for the current handover.

| Item | Effective baseline | Evidence / qualification |
|---|---|---|
| Project | CyberRisk & AI Audit Intelligence Platform, V1.0 | Charter v2.1 (`DOC`) |
| Organisation | Meridian Healthcare Group (MHG), exclusively fictional and synthetic | Charter v2.1, DEC-001 (`DOC`) |
| Reference technical commit | `23d9e25c63d3b3c69effcfb27f810bc34eed9577` | Phase 0 handover (`OWN`); pinned documentary inspection (`DOC`) |
| M00 / Phase 0 | M00 accepted; Phase 0 closed with recorded limitations, 2026-12-11 | Owner handover (`OWN`); do not infer closure from older roadmap status |
| Phase 1 | Entry authorised; Phase 1 execution plan approved; Step 1.1 in progress | Owner directions (`OWN`) |
| Architecture | No definitive stack; modular monolith candidate; AC-14 names FastAPI, Streamlit, SQLite | Charter v2.1 (`DOC`) |
| Product scope | Seven modules, S01–S03, AC-01–AC-16; S01 first slice | Charter and roadmap (`DOC`) |
| Repository operations | GitHub Flow, Conventional Commits, Squash and Merge, protected main; Owner approval | GOV-REPO-001 (`DOC`), actual enforcement not retested |
| Product code | No application implementation started | Owner handover (`OWN`), not independently established via full tree/code audit |

## 3. Reconciliation findings

### BR-001 — Roadmap historical Phase 0 status

- **Observation (`DOC`):** Development Roadmap v1.0 §1 says Step 0.9 final kickoff acceptance pending and cites earlier technical baseline `158888a...`.
- **Newer authority (`OWN`):** M00 accepted and Phase 0 closed with recorded limitations on 2026-12-11; protected main reference `23d9e25...`.
- **Disposition approved in principle:** Update current-status references in a controlled documentation change without rewriting historical evidence or changing roadmap phase definitions.
- **Action / status:** Documentation change pending; `OPEN` until integrated and reviewed.
- **Impact:** Documentation accuracy; no demonstrated product-scope conflict.

### BR-002 — README outdated project phase

- **Observation (`DOC`):** Root README labels project status “Phase 0 — Project Foundation & Kickoff”.
- **Newer authority (`OWN`):** Phase 1 entry authorised and execution plan approved.
- **Disposition approved in principle:** Correct the current phase/status in a controlled documentation update; retain unreleased product status.
- **Action / status:** Documentation change pending (`OPEN`).

### BR-003 — Document approval versus integration state

- **Observation (`DOC`):** Charter v2.1 status reads “Approved scope and roadmap decisions; document integration review pending”; Roadmap v1.0 similarly references integration review pending. These strings are present *in the pinned files*, so they are potentially stale internal status statements.
- **Newer authority (`OWN`):** Phase 0 M00 and Phase 1 entry accepted; pinned commit provided.
- **Disposition approved in principle:** Reconcile timestamps, approval wording and actual PR/merge history before marking integration complete; preserve the difference between decision acceptance and repository integration.
- **Action / status:** Integration history not independently cross-checked in this assessment (`OPEN`). Do not claim that a particular PR was merged without evidence.

### BR-004 — Historical environment observations

- **Observation (`DOC`, `HIST`):** ENV-BASE-001 and ENV-VAL-001 document 2026-12-09–11 assessments and earlier reference commits. ENV-VAL-001 includes an old acceptance matrix with AC-074/075 pending before document integration.
- **Disposition approved in principle:** Preserve original assessment date, evidence class, measurements and test outcomes. If needed, append a dated status reconciliation rather than silently retroactively modifying historical results.
- **Action / status:** Historical records retained; follow-up status annotation pending (`OPEN`).

### BR-005 — Open environment and security assurance

- **Observation (`DOC`, `HIST`):** ENV-F001 pending OS security updates (provisional Medium); ENV-F002 shim validation disabled with Secure Boot reported enabled (provisional Medium); ENV-F003 editor consistency effectiveness unverified (provisional Low). Other items include independent YAML parsing, EditorConfig tests, branch protection negative tests RST-006–009, host-key provenance, CI/signing/dependency assurance, Docker daemon access and extension configuration.
- **Disposition approved in principle:** Carry findings forward with actual owner, severity, evidence, dependency, mitigation and reassessment conditions. Prioritise before the affected workload rather than requiring arbitrary premature host changes.
- **Action / status:** `OPEN`; no configuration change or retest conducted in Step 1.1. Avoid publishing sensitive workstation/SSH details.

### BR-006 — Architectural decision record backlog

- **Observation (`DOC`):** ENV-BASE-001 records WS-DEC-001 (progressive workspace isolation) and VSC-DEC-001 (editor-neutral standards) as approved decisions. ENV-VAL-001 describes NL-DEC-001 as a recommendation, not an independently approved ADR.
- **Disposition approved in principle:** Formalise material accepted decisions into concise ADRs with links to original approvals; do not retroactively label the newline recommendation as approved. Do not block core architecture analysis with disproportionate auxiliary-tool process.
- **Action / status:** ADR authoring deferred to appropriate Phase 1 design/documentation work (`OPEN`).

### BR-007 — AI-002 workflow decision D-006

- **Observation (`DOC`):** Charter §4/§13 describes a proposed two-workflow AI-002 design (documentary clinical draft and executable synthetic administrative billing documentation), explicitly pending Phase 1–2 approval.
- **Disposition approved in principle:** Maintain D-006 as **Proposed**, not silently approved or implemented. Resolve intended purpose, data boundaries, no-clinical-execution boundary and security assumptions in architecture work; defer detailed regulatory classification to Phase 2.
- **Action / status:** `OPEN`; blocks final approval of the affected architecture, not initial PRS drafting.

## 4. Carry-forward risk and assurance register (summary)

| Item | Recorded state | Dependency trigger | Required next evidence |
|---|---|---|---|
| ENV-F001 | Open, provisional Medium | Before relevant host maintenance / exposed or security-sensitive execution | Owner-authorised maintenance evidence and reassessment |
| ENV-F002 | Open, provisional Medium | Before relying on boot integrity assurances or changing boot policy | Safe investigation and explicit change approval if needed |
| ENV-F003 | Open, provisional Low | Before declaring editor consistency verified | Independent representative file checks |
| RST-006–009 | Not executed | Before claims of complete branch protection behavioural assurance | Authorised non-destructive/disposable testing with limits stated |
| Independent YAML parsing | Deferred | Before relying on YAML workflow/template correctness | Parser execution and results |
| CI, signing and deeper dependency/security checks | Deferred | Prior to relevant code/release assurance gates | Design, implementation and actual recorded validation |
| Docker daemon access | Operational limitation | Before container-dependent prototype or runtime | Access assessment without automatic privilege escalation |
| AI-002 D-006 | Proposed | Before affected architecture approval | Owner decision with scope and risk rationale |
| Regulatory/source freshness | Deferred Phase 2 | Before legal applicability/compliance statements | Versioned primary-source register and applicability assessment |

Do not treat open items as failed tests unless failure was observed; do not treat deferred tests as passes. A documented acceptance of limitation does not erase the finding.

## 5. Scope preservation / reconciliation controls

The following are unchanged by this Step:

- S01 privileged identity, S02 operational resilience and financial exposure, S03 AI security/governance; S01 first complete slice.
- M01–M07 functional modules, seven shared capabilities, AC-01–AC-16 release gates and eleven roadmap phases including Phase 0.
- One sector-neutral product, fictional MHG implementation, entirely synthetic fixtures, no real ransomware execution or clinical decisions.
- DORA as separate voluntary benchmark for MHG; no presumed legal applicability; Phase 2 primary-source revalidation.
- Deterministic financial modelling with separate clinical, continuity and financial dimensions; no duplicate loss or monetisation of lives.
- Human-reviewed, read-only AI assistant suggestions; local isolated model evaluated later with licences and resources checked.
- No production connectors, production deployment, enterprise auth, multi-tenancy or microservices within V1.0.

## 6. Proposed corrective documentation actions

These are **planned**, not performed:

1. In a controlled documentation PR, update README current phase and Roadmap stale Phase 0 status, with a dated note pointing to M00 acceptance.
2. Reconcile Charter/Roadmap document-control statements with verified integration and acceptance evidence without altering their approved substantive scope.
3. Add a dated supplemental note for the environment's historical acceptance matrix only when later closure evidence is independently located.
4. Track BR-001–007 and the ENV/security items in the PMO or corresponding GitHub Issue(s), avoiding duplicate competing records.
5. Draft concise ADRs for WS-DEC-001 and VSC-DEC-001 when needed; explicitly distinguish NL-DEC-001 recommendation.
6. Carry D-006 into Phase 1 architecture review and Phase 2 methodology/applicability review.

All repository changes require a GitHub Issue, branch, diff review, appropriate validation, PR and Owner acceptance before Squash Merge. Direct changes to protected `main` are prohibited. Repository integration of these two documents authorised by Owner on 2026-12-11; corrective actions BR-001–007 are separately scoped and remain pending.

## 7. Step 1.1 validation and acceptance state

| Check | Outcome at content acceptance, before PR #12 |
|---|---|
| Pinned documentary references inspected | Completed: Charter, Roadmap, AGENTS, repository governance/security, environment baseline/validation, README, CONTRIBUTING, SECURITY |
| BR-001–007 dispositions | Approved in principle by Owner, 2026-12-11 |
| Requirements strategy | Approved in principle by Owner, 2026-12-11 |
| Documents prepared | Owner-accepted documents; static checks reviewed |
| Repository integration | NOT_PERFORMED |
| Step 1.1 final Owner Acceptance | PENDING (post-integration) |

### Follow-up verified on 2026-12-14

- **Integration.** [PR #12](https://github.com/pmclamas/cyberrisk-ai-audit/pull/12) added only REQ-PLAN-001 and REQ-BASE-001 on 2026-12-11. Reviewed head `10b4e876801424643c1fe7d4afc45f01398b0b6a` and [integrated commit 26c7d8c](https://github.com/pmclamas/cyberrisk-ai-audit/commit/26c7d8cf6d56ee71df9809454e36caaedd7b96e0) share tree `0d8a365a3feac9db921b6624f7f5a3941c78919b`.
- **Owner Acceptance.** On 2026-12-14 the Owner closed Step 1.1 with recorded limitations and authorised Step 1.2 planning. The PRS remains pending.
- **BR-001–003.** [PR #10](https://github.com/pmclamas/cyberrisk-ai-audit/pull/10) integrated Charter v2.1 and Roadmap v1.0 at [23d9e25](https://github.com/pmclamas/cyberrisk-ai-audit/commit/23d9e25c63d3b3c69effcfb27f810bc34eed9577). The Owner accepted M00 on 2026-12-11. [Issue #13](https://github.com/pmclamas/cyberrisk-ai-audit/issues/13) tracks reconciliation of the current status references.
- **BR-004.** The PMO Quality & Acceptance Register records [PR #6](https://github.com/pmclamas/cyberrisk-ai-audit/pull/6) integration for AC-074 and final Step 0.5 acceptance for AC-075 on 2026-12-11. The [environment validation matrix](../development/environment-validation.md) preserves the earlier results. No deferred test changes status through this note.
- **BR-005–007.** Environment and security follow-up, ADR work and D-006 remain outside this correction.

## 8. References

- [Requirements Engineering Plan](requirements-engineering-plan.md)
- [Master Project Charter v2.1](../governance/master-project-charter.md)
- [Development Roadmap v1.0](../governance/development-roadmap.md)
- [Repository Governance Policy](../governance/repository-governance.md)
- [Repository Security Baseline](../governance/repository-security-baseline.md)
- [Development Environment Baseline](../development/environment-baseline.md)
- [Development Environment Validation](../development/environment-validation.md)
- [Agent Instructions](../../AGENTS.md)
