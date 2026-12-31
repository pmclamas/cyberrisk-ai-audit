# Information flows and trust boundaries

**ARCH-FLOW-001 · v0.2 · S1.4-WP03 · 31 December 2026 · Logical design**

A comparable retest can support a decision. Only the authorised operator can record that decision through M05. The same separation applies to model output, report snapshots and calculated figures. Each crossing must identify the exact information that may move and the authority that may act on it.

![Logical information flows, controls and decision rights](information-flows.svg)

Read the [crossing register](trust-boundary-register.tsv) for individual directions and the [scenario review](scenario-boundary-review.md) for worked decisions. The diagram groups related operations. A line represents a possible information exchange subject to its guard. No deployment topology, shared process, storage technology or sequence of atomic commits is implied.

## 1. How to read the register

The 48 rows refine the 13 interfaces in [ARCH-CTX-001](system-context-and-actors.md) and the [32 record families](information-ownership.md) in [ARCH-DOM-001](domain-responsibilities.md), both based on the accepted v0.1 checkpoints. There are 39 directional perimeter flows and nine internal handovers. Internal means inside the logical product. A local model or destination still crosses a boundary. The register covers the identified families of protected operations. Every instance inherits the rules below.

| Field | Interpretation |
|---|---|
| Flow, interface, direction | Stable local review key. IN and OUT are relative to the product. INT is a change of responsibility or trust within it. Each row has a primary boundary. The global safeguards always apply. |
| Source, destination, input trust | The initiator or producer and the receiving responsibility. Untrusted requests and content convey no rights. Restricted data need scope checks. Derivatives and references require independent validation before reuse. |
| Authority, context, writes | Authority decides whether the operation is admissible. Context identifies governed families in scope, including proposed inputs. Resolve each existing fact through its WP02 owner at the exact revision. Writes is the maximum permitted set per operation, with only the named writer. A dash means no business write. F47 records protected activity separately. The write set belongs to the authorised writer under the named authority. A source may propose an input only. For F35 the M07 rule owns admission to O29. CAP-ASSISTANT and the model have no write permission. |
| Validation, failure, lineage | Apply checks before disclosure, mutation or reliance. If any check fails, deny the affected operation or record only an authorised non-favourable disposition. Record scoped provenance with the governing record. Use only the necessary subset of keys in the protected event. |
| Requirements | Selected review anchors against the approved revisions at the pinned commit. They do not create RTM edges, expand permissions or claim full coverage. |

**Per owner** means one owner for each selected resource. F38 returns only a specifically permitted record or projection through its owner. O19 review requires M04 and a permitted auditor operation. O27 can be consulted under M07 with restricted answers kept out of model context. F39 and F40 can request only O01 from M01, O04 and O05 from M02, O09 from M03, O15 and O17 from M04, and O31 from M06. **Origin** means the enforcing function controls disclosure of its own status. F48 never retrieves O19. F46 records generation under M06. The external destination cannot write back.

Every context reference crossing owners implies a scoped handover from the authoritative module to the named consumer before the target operation. Check the source's read permission and the destination's purpose independently. Pass only the required fields, IDs, revisions, observation time, as-of scope, units, limitations and review status where applicable. A missing, mismatched or stale prerequisite blocks reliance on that fact. An authorised historical read remains possible if labelled. A human submission cannot replace the owner's lookup. No buffer, log, response or local file becomes an independent authority.

## 2. Boundary rules

| Boundary | Enforce at entry and before effect | Refusal or containment |
|---|---|---|
| TB-01 · Source admission | OP-01 selects an expressly registered synthetic fixture or permitted curated reference. Confirm lab scope, source version, classification, approved location, file kind, bounded size, structure, value domains, units and relationships before use. Verify provenance independently of embedded claims. | Fail closed on real or unclassified records, secrets, disallowed locations, unsupported types, excessive inputs and invalid scope. Exclude content from routine logs. A staged proposal has no authority. |
| TB-02 · Human operation | Check actual local operator or process, operation, resource, purpose, revision and prerequisites. Record relevant simulated role, reason, time and review scope separately. Recheck authority when acting on a previous read. | Deny unknown callers, stale revisions, unapproved writes and role-only claims. Preserve original evidence, prior decisions and independent attribution. |
| TB-03 · Evidence and execution | Link O13 and O14 to O16 and O15 by stable references. Separate input, expected result and observation. Verify payload integrity against an independently controlled reference at admission and before reliance. Preserve observation and collection/import times separately. | Missing bytes cannot have a payload digest. No trusted reference means unverified. A mismatch is an integrity exception. An admitted incomplete artefact retains its own provenance. A denied import cannot create a successful run. |
| TB-04 · Cross-domain decision | Check source revision, purpose, applicable method and strategy-specific evidence before a consuming decision. O25 precedes workflow-specific O11 and O04. Review them before O26. Require the exact applicable oversight revision, evidence, uncertainty, conditions and simulated authority. | Hold the dependent conclusion if context changes. Keep earlier decisions historical. A mitigation, a risk review and a normative assessment remain distinct. |
| TB-05 · Evaluation | Bind the authorised workflow and isolated administrative trial to O27. Keep independent expected results outside the model. Only CAP-EVALUATION can record O28. Score failures, invalid responses and exclusions transparently. | Withhold dispatch while the workflow or isolation is unresolved. Clinical review stays documentary. A tool request is an observation to assess, never an instruction to perform. |
| TB-06 · Assistant | Enforce local isolation, no unapproved network or host access and no tool grants. M04 decides every retrieval before inference. M07 checks returned claims, exact references and limitations before O29. | Reject out-of-scope requests and unsupported assertions. Preserve a valid original suggestion separately from correction. No generated text can approve, write or delete an assessed record. |
| TB-07 · Projections and delivery | Check the authorised local boundary, request, resource and minimum response independently. Reconcile persistent data with scope, as-of date, population and definitions. Check export location and format safety at release. | A valid selector may still be forbidden. No implicit report creation through retrieval, role-based elevation, active content or partial export presented as complete. |
| TB-08 · Events and diagnostics | Every protected allow or denial routes minimum attributable metadata to F47. F48 may return a safe reason to the approved caller or diagnostic destination. | Keep event history protected. Never disclose hidden records, raw input, credentials, prompts, model output or stack traces in routine diagnostics. No external telemetry. |

## 3. Five logical decisions

### FLOW-01 · Authorise each effect

Treat OP-01 as the single local operator. R-01 through R-08 describe simulated perspectives. They can qualify a decision under the applicable policy but cannot authenticate a caller. A local client, model, fixture or selected dashboard view cannot inherit OP-01 privileges. Validate local service exposure and operation scope separately. Default deny unknown or unapproved operations. This costs repeated checks at handovers and prevents a valid read from silently granting a subsequent write. A hostile host administrator and independent multi-person separation of duties remain outside the assurance claim.

### FLOW-02 · Preserve evidence before relying on it

F01 through F09 stage inputs only. F10, F11, F16, F19 and F26 record human-controlled definitions. F12 can authorise manual evidence, an explicit absence or a scoped collection. F13 and F14 link observation and execution. If invalid data occur within an authorised run, retain only the permitted error context. A request denied before execution has a denial event, with no invented audit run. A mismatch cannot update its own trusted reference. Corrections require a new linked revision and authorised review. This keeps incomplete evidence distinguishable at the cost of retaining additional history.

### FLOW-03 · Keep consequential decisions separate

M04 supplies a reviewed observation to M02, M03 or M05. M05 can request a retest through F22 and a scoped F12. F23 checks comparability. F24 requires a new human decision and F25 independently considers risk. F17 separately assesses normative requirements. For AI, M01 supplies O03. M07 reviews O24 and O25, M02 owns the shared risk and M03 owns applicability. M07 consumes those results for O26. A simulated deployment is not a real action. Supplier exposure uses F08, F10 and F18 across S02 and S03. This approach requires explicit handovers and avoids duplicate scores or automatic closure.

### FLOW-04 · Separate evaluation from assistance

IF-08 and IF-09 have distinct purposes, inputs, outputs and failure handling. Keep AI-001 and AI-003 at reviewed screening depth and AI-002 at deep review. D-006 remains open. Administrative evaluation requires explicit approval of the workflow, protocol, model rights, local feasibility and isolation. Clinical inference is excluded. No runtime sharing decision follows. Deterministic AI control checks remain under O14 and O15 (FR-091).

Assistant evaluation uses a separate approved protocol and cases. Exercise the same restricted question and retrieval path under authorised lab scope, return the test observation to F29 under an independent case identity and retain it apart from business suggestions. Do not send golden answers to inference. Report unsupported suggestions, invalid references, access violations, disclosure and contamination outcomes with their respective protocol, denominators and limitations. No rate follows from this design.

### FLOW-05 · Control release and failure recovery

Use a protected event path and a separate minimal response. F47 records event ID, time, operation and correlation ID, actual caller or process, separately labelled simulated role when relevant, permitted opaque resource identifier, decision or affected revision when available, outcome and safe reason class. Denied requests retain only authorised metadata. A missing identity on an attempted request is recorded as unknown. It cannot satisfy a human decision. Protect event append and review, deny routine overwrite or deletion. A logging failure must never become permission to proceed.

| Failure or retry | Required visible outcome | Evidence before resumption |
|---|---|---|
| Payload saved without a valid reference, or reference without payload | Isolate incomplete work from reliance. Retain the prior valid version. | Reconcile both sides, scope, digest and event. Recollect if the original cannot be established. |
| Required event cannot be recorded | Denial remains in force. Withhold protected disclosure, mutation or publication. Flag incomplete work via a bounded local failure signal. Never log the failure recursively. | Restore event handling, account for the interruption and review affected operations. Never fabricate a missing success event. |
| Concurrent revision change or interrupted decision | Do not expose a partially final decision. Preserve earlier history and block dependent claims. | Recheck authority, input revisions and result by operation ID. Obtain a fresh disposition if the decision basis changed. |
| Retry or interrupted export | Never repeat a financial effect, decision or delivery automatically. Treat uncertain delivery as unresolved. | Match operation, scope and snapshot. Reconcile actual outcome and release only a verified complete output to an authorised destination. |

Before releasing data, establish that mandatory lineage can be preserved and record the authorisation. Distinguish an authorised attempt from confirmed delivery. If confirmation fails after release, surface the uncertainty and review exposure. No rollback of an external copy is assumed. The mechanism for coordinating records and files remains open.

M06 uses scoped projections and stable source versions. A report lists simulation status, source context, uncertainty, as-of time, review status and limitations. Keep data artefacts independently discoverable under their producers. F44 can reference a restricted protocol through the approved result provenance without granting M06 direct access to golden answers. Keep NIS2 assessment and DORA voluntary benchmarking separate. F46 must neutralise unintended formula interpretation under the supported CSV import convention, handle quotes and line breaks, prevent active rendering in PDF and JSON and preserve canonical meaning. Equivalence is semantic across formats. Detached copies remain outside product control.

## 4. Decision dependencies and limits

| Open groups | WP03 contribution | Evidence still needed from the Owner-led review |
|---|---|---|
| B-P01, D-P01 | TB-02 and TB-07 define operation and resource checks | Actual local processes and exposure, architecture alternatives, ADRs and allow/deny evidence. Preserve the FastAPI reference gate AC-14 under CON-010. Replacement requires change control. |
| B-P02, C-P02 | TB-01 and TB-03 separate admission, absence and integrity | Source register, permitted roots, limits, field rules, time semantics and digest policy |
| B-P03, C-P04, C-P07 | TB-03 and TB-08 preserve evidence and distinguish events from diagnostics | Protected reference custody, retention, permitted event list, dictionary, transaction and failure recovery demonstration |
| B-P04, C-P06, D-P02 | TB-05 and TB-06 constrain AI permissions and workflow scope | D-006 decision, model permissions, isolated runtime, denied egress and tool access evidence, workflow and reviewer linkage |
| B-P05, A-P03, C-P03 | F14, F23, F29 and F35 define refusal points | Approved taxonomy, golden cases, independent expectations, thresholds, protocol and measured results |
| B-P06, C-P05 | F20, F44 and F46 require separate reconciliation | Financial and KPI definitions, supported viewers, encoding and export equivalence, dependency and release review |

This is a scoped contribution to AC-S1.4-05 and AC-S1.4-06. All 24 groups in the [decision register](../requirements/wp05-open-decisions.csv) remain open. The logical A-P02 boundary accepted at WP02 includes substantive financial and AI rules. Executable coverage remains pending. Preserve the 11 conditional options, two Should protocols, environment limitations and pending ADRs. No system topology, deployment, schema, API contract, full threat model, technology selection, compliance conclusion or product verification is approved here.

**Basis.** [Pinned baseline](https://github.com/pmclamas/cyberrisk-ai-audit/commit/70e1f77109110edc42bfa840058017a59d089cac) · [Charter v2.1](../governance/master-project-charter.md) · [Roadmap v1.0](../governance/development-roadmap.md) · [PRS](../requirements/product-requirements-specification.md) · [RTM](../requirements/traceability/requirements-traceability-matrix.csv). See the [review record](architecture-review.md) for checkpoint revisions and integration limits.
