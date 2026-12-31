# System context and actors

**ARCH-CTX-001 · v0.2 · 31 December 2026 · S1.4-WP01 · Logical design**

This document describes the V1.0 perimeter of the CyberRisk & AI Audit Intelligence Platform. The Owner accepted the WP01 context on 31 December 2026. See the [review record](architecture-review.md) for the scope of that decision. The [input revision](https://github.com/pmclamas/cyberrisk-ai-audit/commit/70e1f77109110edc42bfa840058017a59d089cac) is `70e1f77109110edc42bfa840058017a59d089cac`.

## 1. What crosses the boundary?

A local operator supplies synthetic material and requests an audit. The product preserves the scope and origin of each observation, presents findings and decisions for review, and produces scoped reports. The operator can record a simulated change and request a retest. The platform never reconfigures the represented system.

![Local product boundary with an operator, synthetic sources, reference material, isolated model and local outputs. The register below gives the text equivalent.](system-context.svg)

**Reading the diagram.** Arrows represent logical exchanges. A single operator can use several interfaces. The eight MHG roles describe whose perspective or decision a record represents. They have no direct system channel. All arrows are local. File locations, transport, permission mechanisms and process placement remain open.

| Boundary | Included | Outside or reserved |
|---|---|---|
| Product | Shared inventory, cyber and AI risk, UCF, evidence and findings, treatment, reporting and AI governance (M01–M07). Audit checks, evidence handling, evaluation, assistance, finance, REST API and dashboard are shared capabilities. | The diagram assigns no component topology, table ownership or deployment unit. WP02 examines responsibilities. |
| MHG reference | A versioned fictional profile, fixtures, assumptions, policies, simulated decisions and audit outputs exercise sector-neutral functions. | Hospital names, bed counts, care contexts and source-system names belong to the example. No clinical or production operation. |
| Human and tooling | The authorised local operator acts through controlled operations. A local client or viewer is an access path for that operator. The dashboard and local API belong to the product. | The Project Owner controls engineering scope, ADRs and acceptance outside the product. No GitHub, PMO or development-assistant integration. |
| Model | The platform owns evaluation scope, retrieval restrictions, validation, provenance and human review. One isolated local model is a required evaluation dependency. | Show the inference endpoint separately to expose the untrusted exchange. It remains inside the controlled lab. This placement implies neither a separate service nor a runtime choice. |

## 2. Actor register

Only OP-01 operates the product in this context. Each R-role below is a **simulated business perspective** grounded in Charter §2. An entry records whose judgement is represented. It never authenticates the operator or grants access. The named views are informational. No approval hierarchy or additional user accounts are inferred.

| ID | Actor | Purpose and information | Decision rights and limits | Relevant channels |
|---|---|---|---|---|
| OP-01 | Authorised local operator | Select input scope, run an assessment, inspect results and request an export. | Exercise only permitted operations. Record simulated decisions with attribution and rationale. Cannot bypass review, overwrite original evidence or award engineering acceptance through the product. | IF-01 through IF-13 |
| R-01 | Executive management | Review material risk, continuity, financial exposure and outstanding action. | May represent a documented risk decision within the scenario. An executive view confers no approval authority. | IF-07, IF-11, IF-12 |
| R-02 | CISO/IT Security Manager | Supply control context and remediation evidence, review findings and request retest. | May propose treatment and report a change. A claim of remediation cannot close an action. | IF-02, IF-03, IF-07, IF-11 |
| R-03 | Clinical Safety Lead | Review service dependency and care continuity impacts. | May record safety concerns and escalation advice. No clinical determination or monetary valuation of harm. | IF-03, IF-07, IF-11 |
| R-04 | DPO | Review data purpose, minimisation and applicability assumptions. | May record a privacy review or concern. Cannot authorise real patient data or confer legal compliance. | IF-04, IF-06, IF-07, IF-11 |
| R-05 | AI System Owner | Describe intended uses, model changes, oversight and evaluation limitations. | May propose a deployment disposition. A simulated human decision requires reviewed evidence. No model approval or operational deployment. | IF-04, IF-07, IF-08, IF-11 |
| R-06 | Billing/Finance Owner | Review synthetic volumes, delay, recovery, loss and cost assumptions. | May document assumptions and reconciliation. Cannot infer a loss from delay or post transactions. | IF-03, IF-07, IF-11, IF-12 |
| R-07 | Procurement/Vendor Manager | Supply simulated supplier dependencies and review third-party risks. | May propose mitigations. Cannot contact suppliers or certify their controls through the platform. | IF-05, IF-07, IF-11 |
| R-08 | Internal Auditor | Define scope, assess sufficiency and review findings, draft suggestions and retests. | May record a scoped simulated disposition. A passing retest alone cannot close an action. No claim of independent assurance. | IF-07, IF-09, IF-10, IF-11, IF-12 |

A synthetic IAM lead, action owner, reviewer or test account in a fixture is an attributed record or subject. Such labels do not create an additional authenticated actor. OP-01 is accountable for the local interaction even when the record represents a different role. A single operator cannot demonstrate independent segregation of duties.

## 3. External interaction register

**IN** enters the product, **OUT** leaves it, **BOTH** identifies request and response. OP-01 mediates, initiates or supervises each exchange. The peer column identifies the counterparty or artefact. The actor table identifies the relevant simulated perspectives. IDs denote logical interaction families, never endpoint counts. Every input is untrusted until its scope, provenance and admissibility have been checked. Operational data must be synthetic. Public or licensed reference material is recorded as source metadata within permitted use.

| ID | Direction | Peer | Purpose and data | Authority and failure boundary | Requirement anchors |
|---|---|---|---|---|---|
| IF-01 | IN | Local lab files | Establish fictional assets, processes, owners, dependencies, criticality and versioned check fixtures with independent expected results. Include synthetic LIS, endpoints, connected medical devices and networks where relevant. | OP-01 selects the lab scope. Reject unapproved sources, secrets or real data. Expected results remain separate from observations. | FR-001, FR-002, FR-004, FR-047, SEC-002, CON-004 |
| IF-02 | IN | S01 IAM fixtures | Assess effective privilege, membership, policy, MFA, reviews and authentication events for EHR, PACS and administrative systems. IAM/Active Directory is represented by fixtures. | Input cannot grant access. Preserve absent, invalid and negative observations separately. No directory query or credential use. | FR-049, FR-050, FR-051, FR-029, SEC-005 |
| IF-03 | IN | S02 disruption and finance fixtures | Supply EHR, PACS and ERP/billing dependencies, outage, backup and recovery records, targets, queues, volumes, shares and costs. | Simulate unavailability only. Require explicit financial assumptions, distinguish delay from loss and reconcile any S01 overlap. Keep care impact separate. | FR-059, FR-066, FR-067, FR-069, FR-073, CON-015 |
| IF-04 | IN | S03 AI inventory and case files | Screen AI-001 and AI-003. Scope AI-002 by purpose and workflow, with synthetic administrative documents, versioned golden cases and independent expectations. | Clinical scope stays documentary. D-006 is open. No clinical inference or therapeutic action. Never disclose expected answers as model observations. | FR-006, FR-076, FR-077, FR-084, CON-006 |
| IF-05 | IN | Synthetic supplier records | Relate software, cloud, backup and model supplier dependencies and updates to S02 and S03. | Documentary assessment only. No supplier connection, contract action or fourth deep scenario. | FR-074, FR-118, CON-002 |
| IF-06 | IN | Curated reference material | Record policy and control sources, versions, applicability assumptions and permitted references to laws, frameworks and standards. | Human curation. Preserve limitations and dates. No live feed, unrestricted reproduction or automatic determination. DORA stays a distinct voluntary benchmark. | FR-016, FR-019, FR-023, DAT-003, CON-017, CON-018 |
| IF-07 | BOTH | OP-01 | Submit engagement scope, run or retest request, manual evidence or absence, rationale and simulated human decisions. Return scoped outcome, limitations and history. | Require permitted action and explicit attribution. A correction preserves the original. Require strategy-specific evidence and human review before closure. No change to source systems. | FR-041, FR-027, FR-029, FR-038, FR-039, FR-040, FR-081, SEC-004, SEC-017 |
| IF-08 | BOTH | Isolated local model under evaluation | Send an authorised synthetic administrative case. Return untrusted output or failure for independent evaluation. | Conditional on approved workflow and protocol. Preserve failures and observation lineage. No live document, clinical inference, decision rights or unauthorised tool access. | FR-082, FR-083, FR-088, FR-090, DAT-017, SEC-010, SEC-013 |
| IF-09 | BOTH | OP-01 and isolated local inference | Receive an audit question. Supply only authorised read-only evidence context for assistance. Return a labelled draft with evidence IDs, rationale and limitations for human review. | Bound retrieval before inference. Validate the output and references. Reject unsupported assertions. Log human disposition via IF-07 without changing original evidence or suggestion. Model reuse is undecided. | FR-093, FR-094, FR-095, SEC-011, SEC-012, SEC-014, DAT-018 |
| IF-10 | BOTH | Operator-controlled local API client | Request and retrieve scoped assets, controls, runs and outcomes, findings, cyber/AI risks and reports. | Only authorised local retrieval is represented. No implied API write surface. Reject disallowed scope. | FR-098, FR-099, FR-100, FR-101, FR-102, FR-103, FR-104, SEC-001, SEC-004 |
| IF-11 | BOTH | OP-01 via local dashboard | Supply filters and receive scoped auditor, GRC/risk or management views. Include query-derived KPIs, scope and denominators. | A view never elevates permissions or changes records. Reconcile results against the same persistent scope. | FR-105, FR-106, FR-107, FR-108, FR-109, FR-110, DAT-019 |
| IF-12 | OUT | Local export destination | Deliver scoped PDF, CSV or JSON with simulation notice, source history and limitations. Includes audit, regulatory, executive, third-party, AI and financial outputs. | OP-01 requests an authorised export. Refuse unsafe destinations and unauthorised content. Detached copies cannot change source records. No automatic delivery. | FR-114, FR-115, FR-116, FR-117, FR-118, FR-119, FR-120, FR-121, FR-122, SEC-018, DAT-020 |
| IF-13 | OUT | Local operator and approved diagnostic destination | Return minimised errors, rejection reasons and permitted diagnostic information for review. | Exclude secrets, payload dumps and unauthorised records. Protected audit history remains under product control. No external telemetry. | SEC-006, SEC-008, SEC-009, DAT-022 |

IF-07 describes human control of the audit lifecycle. IF-10 and IF-11 describe ways to retrieve or view results. These distinctions leave the mechanism for recording decisions open. IF-08 and IF-09 identify two different purposes for inference, without fixing how many processes will run.

## 4. Scope tests for the Owner

| Question | Proposed interpretation | Basis |
|---|---|---|
| Can an IAM administrator correct MFA through this product? | No. An operator supplies a new synthetic observation for a comparable retest. If the prior field is absent, record a gap. If explicitly disabled under the applicable policy, preserve the finding. Maintain earlier observations in both cases. | IF-02, IF-07, FR-033, FR-039, FR-051, FR-058 |
| Does opening the executive view approve a risk treatment? | No. Record a separate human judgement with rationale and applicable evidence. The view and exported copy are representations. | IF-07, IF-11, IF-12, FR-038, FR-040, SEC-017 |
| Can a report or model suggestion alter evidence? | No. A suggestion can be reviewed and corrected through an attributed human action. The original observation and suggestion survive. | IF-07, IF-09, IF-12, SEC-013, DAT-018 |
| Is the AI-002 two-workflow proposal accepted by drawing its boundary? | No. The clinical branch remains documentary. The administrative evaluation is conditional on D-006 and the authorised evaluation protocol. | IF-04, IF-08, FR-077, CON-006, CON-013 |

## 5. Exclusions, unresolved choices and handover

V1 excludes public production deployment, live connectors, enterprise authentication, multi-tenancy, microservices, real patient data or credentials, malware execution and mandatory paid runtime services. Product dependencies must be free and open-source. The reference gate AC-14 remains binding under CON-010. This context makes no architecture, package, licence, dependency or technology selection. It supports no legal, certification, safety, release or effectiveness claim. Regulatory source and applicability review remain in Phase 2.

- [WP02](domain-responsibilities.md) separates FR-006 inventory identity in M01 from FR-076 and FR-077 assessment and oversight in M07.
- [WP03](information-flows-and-trust-boundaries.md) examines B-P01, B-P02, B-P03, B-P04, B-P05, B-P06, C-P04, C-P06, C-P07, D-P01 and D-P02. Priorities include actual local authority, read-only retrieval, export handling, isolation and failure paths. This register establishes neither a final permission model nor a validated trust boundary.
- [WP04](architecture-review.md) reviews all 24 open groups, proposed trace references, limitations and approval evidence. All 11 check options and both Should protocols retain their dispositions. No approved RTM field changes. The references above are review anchors only. A DESIGNED_BY relation needs exact approved scope, revision, path and commit.

## 6. Sources and status

Use [Charter v2.1 §§1–7 and 9–14](../governance/master-project-charter.md), [Roadmap v1.0 §§1–3 and 5–6](../governance/development-roadmap.md), [PRS](../requirements/product-requirements-specification.md), [FR catalogue](../requirements/functional-requirements-catalogue.csv), [NFR, SEC, DAT and CON catalogue](../requirements/non-functional-requirements-catalogue.csv), [S01 walkthrough](../requirements/s01-early-validation.md), [RTM Appendix A](../requirements/requirements-traceability-matrix-specification.md) and [open decisions](../requirements/wp05-open-decisions.csv) at the input revision. The walkthrough is illustrative. Final check selection remains in Phase 2.

WP01 supplies documentary evidence for AC-S1.4-01 and AC-S1.4-02. Acceptance covers the logical scope only. Step closure and milestone M01 require separate decisions.
