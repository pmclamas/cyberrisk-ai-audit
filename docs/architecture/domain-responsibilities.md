# Domain responsibilities and information ownership

**ARCH-DOM-001 · v0.2 · S1.4-WP02 · 31 December 2026 · Logical design**

**Ownership rule.** Assign a single accountable function to each governed fact or transition. Let shared capabilities perform bounded operations on its behalf. Keep business decisions distinct from technical observations. This permits one audit record to support multiple judgements without giving several modules authority to edit the same fact.

[Information ownership matrix](information-ownership.md) · [Requirements review index](architectural-requirements-review.tsv) · [Accepted system context](system-context-and-actors.md)

The Step 1.4 plan and ARCH-CTX-001 v0.1 including CTX-01–04 were approved on 31 December. The [review record](architecture-review.md) distinguishes accepted checkpoints from the integration revisions. The [Git input baseline](https://github.com/pmclamas/cyberrisk-ai-audit/commit/70e1f77109110edc42bfa840058017a59d089cac) includes the approved PRS and RTM. It predates both architectural candidates. The RTM's own historical input remains 01141ad. This document proposes no change to requirements, technology, public interfaces or release gates.

## 1. Responsibility map

The seven Charter modules provide the functional vocabulary. A module label identifies accountability here. It makes no commitment about components, processes, packages, physical storage or one bounded context per module. The simulated business owner in O01 or O20, the local operator OP-01 and the Project Owner exercise different responsibilities.

| Function | Owns | Takes as input | Prohibited shortcut |
|---|---|---|---|
| M01 · Asset & Business Process Inventory | O01–O03 · Shared identities, declared scope and dependency revisions | Authorised synthetic profiles and source context | Treat a named owner, supplier or inventoried AI system as validated |
| M02 · Cyber & AI Risk Assessment | O04–O08 · Risk, residual judgements, financial assessment and supplier risk | Inventory, reviewed evidence and controls, workflow scope, treatment references | Convert an ordinal score to money or an action state into reduced risk |
| M03 · Controls & Compliance / UCF | O09–O12 · Catalogue, mapping, applicability and normative assessment | Source editions, workflow context and scoped M04 assessments | Derive compliance directly from a mapping or passed check |
| M04 · Gap Analysis & Evidence | O13–O19 · Engagement, execution, evidence custody, findings, control assessments and audit-event history | Scoped inventory, policy, control definitions, observations and review | Treat an unavailable observation as a tested failure or assume control effectiveness |
| M05 · Risk Treatment | O20–O23 · Actions, strategy, comparability and closure | Reviewed finding and risk, new retest and supporting evidence | Modify execution history or let a machine approve treatment |
| M06 · Executive Dashboard & Reporting | O30–O32 · Presentation definitions, snapshots and exports | Authoritative scope, versions, values and limitations from source owners | Recalculate source decisions, change a denominator or accept edits from exports |
| M07 · AI Governance & Risk | O24–O29 · AI scope, workflows, oversight, evaluations, assistant review and simulated deployment | M01 identity, M02 shared risk, M03 applicability and M04 evidence | Create a parallel risk register, accept a model decision or perform clinical inference |

### Shared capabilities

| Capability | Responsibility and authorised output | Limit |
|---|---|---|
| CAP-AUDIT | Under M04, check O14 preconditions and append O15 outcomes, including deterministic AI checks | No autonomous finding, treatment closure or release credit |
| CAP-EVIDENCE | Under M04, preserve O16 provenance, O17 review history and O19 protected events | Cannot supply its own human judgement, replace a trusted reference or create evidence from absence |
| CAP-FINANCE | Under M02, derive O07 from O06 and preserve intermediate calculation context | Cannot approve its assumptions or include clinical harm as revenue loss |
| CAP-EVALUATION | Under M07, apply O27 and record O28 with separate trial and scoring evidence | Cannot tune the expected result to match a trial or change a deployment decision |
| CAP-ASSISTANT | Retrieve authorised O16 excerpts and return an untrusted draft to the O29 validation path | No direct write, approval, tool grant or correction of source evidence |
| CAP-API | Expose scoped asset, control, audit, finding, risk and report retrieval under IF-10 | No independent data authority or implied mutation endpoints |
| CAP-DASHBOARD | Present scoped persistent projections and O30 definitions under IF-11 | No privilege escalation through a view or alternative KPI store |

The local operator initiates authorised actions. R-01–R-08 supply the simulated perspective and review attribution. A change to a reviewed record must identify the prior revision, scope, operator action, rationale and resulting revision. High-level authority here leaves enforcement, roots, permissions, retention and concrete failure handling to [WP03](information-flows-and-trust-boundaries.md) and subsequent work.

## 2. Logical decisions

These alternatives were compared for authoritative identity, auditability, least privilege and change cost. The Owner accepted these logical positions at WP02. Explicit handovers require extra scope and version checks. They avoid reconciling multiple mutable copies. Significant choices remain candidates for ADR review under the [decision convention](../decisions/README.md).

### DOM-01 · Inventory and workflow purpose

A separate AI inventory in M07 would simplify the AI view but require duplicate identity, ownership and purpose changes. Keeping all workflow facts in M01 would couple every asset to specialist oversight. Use O03 as the shared AI identity and declared inventory scope. O25 records the reviewed intended use, data flow and provider/deployer roles for each workflow against an exact O03 revision. M07 owns actual screening results and reviews. A new declared purpose cannot silently validate an existing review. Preserve the earlier record, flag the changed scope and require reassessment before claiming current coverage. FR-006, FR-076 and FR-077 retain their original scope.

### DOM-02 · Evidence, findings and normative judgement

A single check-to-compliance status would collapse execution, design, implementation, effectiveness, requirement assessment and treatment. Keep these records separate. M04 decides evidence sufficiency and records reviewed control judgements. M03 decides applicability and normative assessment using the exact M04 revision. A reviewer can record a manual assessment with evidence where no automated check applies. O16 captures explicit absence without a fabricated digest. A corrupt payload or mismatch cannot support a favourable conclusion. Phase 2 owns the final taxonomy. For O19, M04 is proposed as the custodian of protected event history to keep attribution consistent. Each originator retains its actual decision. A dedicated technical log remains an implementation option.

### DOM-03 · Retest, closure and risk

Letting the test engine close a ticket would make comparisons easy but bypass strategy-specific review. Use M04 for the observed test, M05 for comparability, human treatment decision and closure, and M02 for separately reviewed risk reassessment. For the S01 mitigation example, propose a simulated Internal Auditor review recorded by OP-01, with owner evidence and rationale. Exact reviewer eligibility by strategy remains open. No role label alone grants permission. A human disposition without required evidence is equally insufficient. Any other strategy retains its own review basis. The platform never reconfigures IAM.

### DOM-04 · Shared risk, money and AI decisions

Allocating each scenario its own scores permits inconsistent residual states and duplicate losses. Keep one shared risk revision in M02. M07's workflow dossier references it, together with the reviewed M03 applicability and M04 control judgement. M07 alone records a simulated deployment disposition. M02 owns financial inputs and results with CAP-FINANCE acting as calculator. Keep delay, recovery, loss and costs distinct. One causal event represented in S01 and S02 needs an explicit reconciliation before aggregation. Supplier exposure uses the same risk register across S02 and S03. No fourth scenario. D-006 remains open. No clinical execution or autonomous approval.

### DOM-05 · Interfaces, projections and shared writers

Letting each interface maintain its own copy would simplify local presentation but create competing correction paths. Keep retrieval and dashboard views scoped and read-only with respect to business records. M06 owns versioned presentation definitions and snapshot identity. The originating domain retains its metrics, meanings and decisions. A changed input yields a new snapshot when required. An earlier export remains a representation of its original scope. The authorised IF-07 decision path is distinct from IF-10 and IF-11. No API write operation follows from this allocation.

## 3. Handover and consistency rules

| Producer and consumer | Minimum information passed | If the precondition fails |
|---|---|---|
| M01 → M04 | Subject and asset revisions, engagement scope, applicable policy and evaluation time | Hold execution or record the non-favourable disposition with reason |
| M04 → M03 and M02 | Evidence or absence, assessment revision, scope, method, sufficiency and review status | Leave the affected judgement unsupported. Do not reuse stale positive results |
| M02 and M04 → M05 | Reviewed finding, risk, affected control, scope and cited evidence | Block an unsupported action link. Preserve any earlier valid history |
| M05 → M04 → M05 | Request and change reference, original run, new comparable run, evidence and explicit reviewer outcome | Keep the action open pending a satisfactory decision |
| M07 → M02 and M03 → M07 | Inventory and workflow revisions, purpose, roles, reviewed risk and applicability references | Block the affected current dossier conclusion if the workflow is stale or mismatched |
| Source owners → M06 | Source revision, scope, as-of time, units or population, limitations and simulation flag | Do not publish a misleading figure. Show the limitation or withhold the affected output |

These exchanges are logical dependencies. A workflow may return to a prior function over time. In particular, O25 must exist before a workflow-specific O11, while O26 consumes that reviewed O11. Likewise O20 precedes a request for a new O15. No pair requires simultaneous independent creation of mutually dependent final records. No new RTM dependency edges are asserted.

**Failure containment.** If the evidence payload survives but its reference cannot be committed, it is unavailable for reliance until reconciled. If a reviewed record exists but a required event is missing, block dependent publication or closure and flag the incomplete operation. A retry must identify the original operation and avoid duplicating a judgement or financial effect. Keep prior valid revisions accessible. C-P04 retains the transaction and recovery design. These are acceptance expectations for later evaluation.

### S01 decision example

In the [accepted illustrative path](../requirements/s01-early-validation.md), O15 records R1 and O16 records E1. Under the applicable policy, an explicit negative value can support a reviewed O17 finding F1. M02 records K1, M05 opens A1. R2 and E2 form a new observation. M05 checks O22 and requires O23 review. M06 can then report P1 with both runs. K1 still requires a separate O05 review. If E0 omits the field instead, record an evidence gap. No F1, K1 or A1 follows from that gap alone. These sample labels illustrate the split of responsibility. WP03 retains the full flow review.

## 4. A-P02 · Logical coverage boundary

Apply NFR-007 and AC-15 to executable product logic that determines a GRC outcome, wherever it resides. Include inventory integrity, risk and UCF decisions, check eligibility, evidence sufficiency, lifecycle guards, treatment and closure, financial allocation and calculations, AI oversight, evaluation scoring, suggestion admission, human review and substantive KPI rules. Include rejection branches and rules embedded in adapters or queries. A module or directory name cannot exclude decision logic.

Pure transport, layout, generated scaffolding, external model internals, test data and documentation aids are potential exclusions only where they implement no product decision. Future exclusions require a reviewed rationale and reproducible file or line scope. Split mixed responsibilities or include the uncertain logic pending review. At measurement, use unique covered eligible executable lines divided by all unique eligible executable lines for one pinned release revision. A zero denominator is undefined. Retain the aggregate minimum of 80% with AI and finance visible in the breakdown. No new sub-threshold. File-level classification, tooling and approval remain with A-P02. There is no measured coverage here.

## 5. Review index and authority

| Review population | Direct | Supporting | Deferred | Total |
|---|---|---|---|---|
| All approved revisions | 153 | 35 | 10 | 198 |
| Phase 1 target subset | 22 | 8 | 5 | 35 |

The target subset includes 15 constraints, 14 security, four non-functional and two data requirements. Five detailed reviews remain for other work in Phase 1 or later verification. They concern setup (NFR-001), feasibility (NFR-009), the Should performance profile (NFR-010), dependency review (SEC-019) and workstation assumptions (CON-014). Their existing constraints still apply. The other five deferred reviews are NFR-006, NFR-011, DAT-021, CON-017 and CON-021. No change of priority, no removal from scope and no closure of a pending decision is proposed.

Of 198 revisions, 101 reference one module, 81 reference multiple modules and 16 have no explicit module. Of the 35 Phase 1 targets, 11 have 27 distinct Phase 1 case designs. Expanding phase ranges contributes ten cases to 17 explicitly tagged cases. The 28 criterion links include AV-NFR-010-02 under both AVC-NFR-010-01 and AVC-NFR-010-02. Count the design once. The remaining 24 targets preserve later verification schedules. All 27 designs remain NOT_TESTED.

The [index](architectural-requirements-review.tsv) preserves immutable requirement ID, revision and approved row digest, baseline module, capability and scenario fields, raw scope and qualifiers, conditional dispositions and open decisions. Read it as an architectural review. DIRECT identifies a fact, boundary or business rule. SUPPORTING identifies a constraint, example, presentation or verification concern. DEFERRED retains an explicit later decision or evidence task. Each rationale explains the review disposition. A deferral never waives a requirement. The column review_focus references O01–O32 or the cross-cutting scopes ALL, ACCESS and GOV. These last three mean general invariants, access boundary and engineering governance. They confer no new write authority.

A record cited for review may be a producer or consumer outside the source module list. For example FR-099 has no direct module assignment. Its API response draws from O01 without adding an M01 membership to that requirement. FR-091 remains scoped to M07 with technical execution delegated through CAP-AUDIT. Preserve every original qualification including indirect or missing scope. Phase 1 case keys are exact joins through the canonical verification matrix, independent of target-phase tags.

Use [Charter §§1–7 and 9–14](../governance/master-project-charter.md), [Roadmap §§1–3 and 5–6](../governance/development-roadmap.md), [PRS](../requirements/product-requirements-specification.md), [RTM Appendix A](../requirements/requirements-traceability-matrix-specification.md) and [open decisions](../requirements/wp05-open-decisions.csv). The 24 groups stay open. Carry 11 conditional check options, two Should protocols, environment limitations and deferred ADRs. Preserve AC-14, synthetic-only scope, local operation and free/open-source runtime constraints. No design credit, installation, service topology, implementation, real data, product execution or release acceptance follows. WP03 covers trust boundaries. Any later DESIGNED_BY relation needs approved scope, revision, repository path and exact integrated commit.
