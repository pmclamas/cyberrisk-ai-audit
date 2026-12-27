# WP-04 Block A — Verification Design Standard

**Revision:** 0.1-pilot | **Date:** 2026-12-26 | **Status:** Owner-approved Block A standard (historical pilot revision)
**Project:** CyberRisk & AI Audit Intelligence Platform V1.0 | **Owner:** Pedro Lamas
**Baseline:** protected main `2d23cc9c0a3e4b23d4d163f21d545967e303219d` (WP-03 accepted; use pinned commit for comparison).

The Owner accepted Block A and authorised Block B on 2026-12-26. This file preserves the approved pilot standard; later consolidation is documented in [WP-04 Verification Design Review](wp04-verification-design-review.md). The pilot package, validation aids and logs are retained in the private review checkpoints, not published as repository dependencies.

## Purpose and scope

Translate accepted WP-03 candidate requirements into explicit, future executable or reviewable verification designs. Do not equate this design with PRS approval, formal RTM, product testing, control effectiveness, compliance or release gate acceptance. The reference baseline comprises 122 FR, 13 NFR, 19 SEC, 22 DAT and 22 CON (198 records, 18 columns); 403 primary and 741 supporting candidate links, none credited; 24 pending decisions. The catalogue's historical Proposed statuses and versions remain unchanged. Preserve AC-01–16 exactly. Owner approvals of WP-03 and the WP-04 methodology do not confer actual verification credit.

## 1. Normalised model

- Requirement: existing immutable reference pair `requirement_id + requirement_version`. Copy the existing priority and scope to the matrix for checking, never redefine them.
- Criterion register: candidate criterion ID `AVC-<requirement_id>-NN`, requirement version and contiguous zero-based, end-exclusive character offsets into the exact acceptance_criteria field. Use meaningful assertion groups, preserve all qualifiers and limitations verbatim. Each group records Positive/Negative/Boundary applicability as Required or reasoned N/A. A single group may include related assertions; its case set must address every assertion, including prohibitions and conditions. Offsets and full concatenation are checked, not proof of semantic adequacy.
- Matrix: one row per criterion-to-case relation. Include requirement/version, criterion, case/version, exact declared verification method, responsible phase, unchanged priority/scope, decision links, design disposition. A case may serve more than one group only where its objective and expected evidence address each mapped group. No duplicate relation within the baseline.
- Verification case catalogue: `AV-<requirement_id>-NN` and case version; kind, method, descriptive title, synthetic input/reference, preconditions, procedure, expected result, expected evidence, responsible phase, owner, decision references, closure condition, design disposition and execution status. IDs are logical documentation references, not product/database IDs. Exact input fixture revisions and execution evidence references are resolved at the responsible phase before running. Never silently reuse an ID for changed semantics; version and revalidate affected links when a requirement or case changes. Split/retire IDs when meaning changes, with a controlled change record.
- Pilot primary-point trace: project existing primary point→requirement/version→applicable criterion→case relation. It is not approval of source coverage, a substitute for reviewing each source point, nor an additional source mapping. Supporting candidates remain pending. Full 403-point review at consolidation; independent semantic and bidirectional review in WP-05 and formal RTM later at Step 1.3.

## 2. Methods and case kinds

**Methods** (must match the catalogue): Test (controlled empirical execution); Inspection (artifact/review checklist); Analysis (independent calculation or assessment); Demonstration (observed task/sequence). Do not require runtime execution for an inspection criterion, and do not invent methods. Every declared method must appear across the requirement's cases; not necessarily for every clause. A case has one primary method.

**Kinds:** Positive = valid input or conforming artefact (not necessarily favourable control outcome); Negative = invalid input, unauthorised operation, flawed artefact or adverse condition with explicit expected handling; Boundary = meaningful threshold/edge/absence/transition where applicable, not arbitrary numerical values; Review = cross-cutting inspection/analysis. Each applicable kind must have an explicit relation; nonapplicability is justified per criterion. A negative case passing means the test met its expected rejection/handling, not that the assessed control passed. For a conditional financial or AI design, preserve all approved assumptions, record undefined quantities and failures; no invented tolerances, denominators, performance budgets or efficacy target.

Every case must be reproducible when executed: input fixture and revision, independent oracle/inspection standard, preconditions, steps, result, evidence, responsibility and phase identified. In the pilot, fixtures not yet approved/created remain named design inputs, not executed or existing artefacts; case expectation may depend on approved methodology. Phase-specific evidence is gathered only when authorised, and Phase 10 consolidates relevant evidence for the existing release gates; a locally passing case does not certify a gate.

## 3. Decision and status rules

- DESIGN_READY: objective and protocol are sufficiently specified for future scheduling subject to normal phase entry; no execution.
- CONDITIONAL: pending decision affects the final fixture, semantics, oracle, methodology, permission boundary or owner disposition. Cite the register ID(s), state a closure condition and do not execute or assert a PASS while unresolved. The 27 pilot cases are all conditional, although the AC-04 threshold itself is approved. A conditional case is valid design only if the expected invariant is explicit and the remaining closure condition is actionable.
- BLOCKED: no meaningful objective/result can be responsibly designed until a decision is taken. Record a finding and owner/phase; do not silently drop it. No such classification was needed for the pilot; this is a documentary judgement for review, not closure of decisions.
- Execution status is independently `NOT_TESTED` for every candidate. In later authorised verification, execution result, evidence revision, observed output/error, disposition and reviewer will be recorded through the approved verification protocol. No fabricated evidence or result. No implied acceptance from a structural validator.
- Pending decisions are baseline records, not new ADRs. D-006 remains pending (D-P02, B-P04, C-P06); no clinical execution or autonomous authority. Should items NFR-010/013 require Owner disposition in A-P05 and do not add release gates. Phase 2 legal/framework editions and applicability remain subject to revalidation. No stack, schema or runtime design selected.

## 4. Verification workflow

1. Freeze exact baseline and source-linked candidate record; segment its acceptance text without altering it.
2. Review normative obligations, constraints and conditions; map suitable positive/negative/boundary and review cases; provide N/A rationale.
3. Ensure each case expected result is independent from observed output. Where wordings depend on approved decisions, name them and bind to the closure condition.
4. Link all methods, scope and priority; retain source-point projection as planning-only.
5. Check referential integrity, text completeness, method and kind coverage, explicit pending decisions, uniqueness, no orphan and all statuses NOT_TESTED. Challenge validator with malformed documentary variants.
6. Perform targeted semantic review; revisit disagreements rather than accepting a structural pass as proof. WP-05 is a separate independent quality review.
7. Incorporate Owner-approved revisions and preserve version history before Block B; Block B covers functional requirements, Block C remaining categories, Block D consolidates. No publication/merge without separate explicit authorisation.

## 5. Reproduction

The pilot package includes the four CSVs, baseline file hashes and remote blob readback, validator and logs. Retrieve the exact 13 baseline change-set files from the pinned commit (maintaining their paths); run `python3 validate-pilot.py --baseline-root /path/to/pinned/repo`. This validates only documentary design and controlled in-memory mutations. Pinned inventory checker and unit-test results are separate supporting evidence; the projected coverage result must remain LINKS_INCOMPLETE before formal approval. Do not treat the diagnostic projection as the RTM.
