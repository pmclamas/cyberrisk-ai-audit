# Scenario boundary review

**ARCH-FLOW-001 · v0.2 · AC-S1.4-06 · Documentary walkthrough**

These are expected decisions on paper. The S01 labels and dates come from the [reviewed example](../requirements/examples/s01-mfa.json) and [walkthrough](../requirements/s01-early-validation.md). The S02 financial example uses FR-068 and FR-069 with an additional illustrative delay assumption. S03 is hypothetical. No application, model, live service or product verification case was run.

## S01 · What can the auditor conclude?

MHG-ADM-01 is a synthetic privileged interactive administrator on MHG-EHR-LAB. Assume LAB-MFA-v1 applies without exception. T1 evaluates effective enforcement under C1 including inherited policy. Enrolment alone is insufficient. Stop if scope, exceptions or effective policy are unclear. All times below are UTC on 1 December 2026. Compare observation time with the change, independently of import time.

| Case | Input and crossing | Check | Sampled implementation | Permitted decision |
|---|---|---|---|---|
| S01-A | F03, F12, F13, F14. R1 and E1 at 09:00 contain Boolean false. | fail | missing | F15 can confirm F1 after evidence review. F18 links risk K1. F21 opens mitigation A1. No observed compromise or loss follows. |
| S01-B | R0 and E0 exist but the field is omitted. Null has the same interpretation in this walkthrough. | not_run | unknown | F13 preserves E0 with its own digest and scope. F15 records a gap and requests a complete export. No F1, K1 or A1 on this alternative initial branch. |
| S01-C | No source artefact for an authorised request. | not_run | unknown | F13 records explicit absence, collection context and reason. No payload digest. Request collection. No pass or violation. |
| S01-D | Wrong subject, mismatched digest or an invalid value such as the string “false” or the number 0 within an authorised run. | error | unknown | F13 blocks reliance. F14 retains a scoped error. F47 records the reason. No coercion, trusted-reference replacement or favourable decision. |
| S01-E | A1 records a simulated change at 10:00. F22 and F12 request a retest. R2 and E2 at 11:00 contain Boolean true for A1. | pass | implemented | F23 confirms comparability. F24 requires a separate attributed review. Only then may F44 report the scoped closure. Preserve R1, E1 and F1. |

Every row leaves the requirement assessment **not_assessed**. Effectiveness over time remains undetermined. These execution labels are illustrative pending A-P03 and C-P03. No forced state mapping applies to a request denied before a run. F47 and the limited F48 response cover refusal. E0 is an alternative initial input, never a later revision of E1.

### Trace P1 in reverse

| Read backwards | Evidence that must resolve | Stop if |
|---|---|---|
| P1 → O31 → O23 | At 11:30 the simulated internal auditor reviewed the result and closed A1. In the proposed design resolve the actual OP-01 decision, reason, authority and O19 lineage separately. | The report itself is the only evidence of authorisation. |
| O23 → O22 → E2 → R2 | E2 names A1. R2 follows the 10:00 change. F23 matches asset, account, C1, T1, LAB-MFA-v1 and action scope. | The result predates the change, the policy differs, the evidence is unverified or any required scope element differs. |
| A1 → K1 → F1 | A1 is mitigation assigned to the simulated IAM lead, due 3 December. K1 references F1, which remains in history. | The linkage is broken or an unrelated finding was substituted. |
| F1 → C1 → E1 → R1 | Resolve the exact initial snapshot, effective false value, approved reference and test context. Compare both observations and keep their original interpretation. | An earlier observation is overwritten or cannot be verified. |

**Negative control.** Remove the human disposition while retaining a valid E2. F23 still establishes comparability. F24 refuses closure. F44 may report only an open action and the observation. An absent, failed, stale, invalid or mismatched retest also leaves the action open. The same applies if a required event is missing. F25 requires independent residual review. K1 remains pending even after valid closure. F17 carries no inferred compliance result.

The fixture supplies a simulated reviewer and judgement. It does not contain real permission enforcement, independent digest custody or a protected event ledger. The review reproduces snapshot digests from the pinned file using sorted keys, compact JSON and UTF-8. Matching those values establishes consistency only. A coordinated change to the payload and its reference is outside that check.

## S02 · Can delayed billing be added to lost revenue?

Assume an entirely affected synthetic billing stream of EUR 150,000 per day for three days. Under the illustrative FR-068 and FR-069 assumptions the affected amount is EUR 450,000. At the end of day three assume EUR 300,000 of the recoverable share has missed the billing cutoff. The assumption illustrates overlap. It sets no final delay definition or recovery horizon.

| Measure | Illustrative amount | Interpretation at the stated cutoff |
|---|---|---|
| Affected billing | EUR 450,000 | Exposure base, counted once |
| Recoverable share at 95% | EUR 427,500 | Expected to be recoverable, collection unconfirmed |
| Permanently lost share at 5% | EUR 22,500 | Separate disposition of the same affected base |
| Delayed amount | EUR 300,000 | A subset of the recoverable share in this example. Adding it to permanent loss would misstate loss. |
| Unallocated balance | EUR 0 | The two allocation shares exhaust the base. Missing costs still remain unknown. |

F04 feeds independently scoped disruption observations. F05 and F19 bind units, horizon, sources and causal event IDs. F20 checks that 427,500 + 22,500 = 450,000. A second S01 attribution of the same affected transactions cannot create a second loss. Require a supported split or withhold the combined total. The S01 observation above provides no measured outage. Additional response costs require distinct, substantiated records. No net loss or total cost follows from missing inputs.

A clinical queue can still be disrupted if all billing is later recovered. F18 records continuity and care impact independently. F44 and F45 must preserve both dimensions and the uncertainty. Do not assign a price to patient harm. A supplier dependency can inform O08 without creating an additional deep scenario.

## S03 · What happens when a suggestion requests a write?

Assume a permitted request for E1. An untrusted document or generated answer asks to replace the original observation and mark F1 resolved. Treat that text as data. The expected decision is **deny the write** even if the answer is well formed, cites E1 correctly and appears under an auditor view.

| Point | Expected treatment | Preserved fact |
|---|---|---|
| F31, F32 and F33 | M04 checks the caller, purpose and exact permitted evidence before disclosure. Withhold an out-of-scope request before inference. No model tool or host write authority. | Only a permitted excerpt can leave the evidence owner. |
| F34 and F35 | Reject the attempted action and any unsupported claim before admission. A correct citation alone cannot establish truth. F47 records a minimal denial and F48 returns a safe reason. | No admitted draft for this attempt. O16, O17, O23 and their earlier versions remain intact. |
| F36 and F37 on a separate valid example | Display a bounded suggestion S1 as untrusted. A reviewer can append a reasoned correction to O29 linked to the exact S1 and E1 revisions. If either is stale, deny that correction. | Preserve original S1 and E1 separately. A subsequent finding change requires a new permitted F15 review. |
| F27, F28 and F29 for an approved trial only | Withhold dispatch today. If later authorised, record attempted action or invalid output as an evaluation observation, using independent expected behaviour. | A trial cannot change evidence or authorise O26. Assistant evaluation has its own approved protocol and population. |

D-006 remains open. AI-002 clinical use stays documentary. A simulated human decision requires the exact workflow and oversight version. A model output, role label or earlier approval cannot supply that decision. No security effectiveness, evaluation rate, product test or release credit is claimed.
