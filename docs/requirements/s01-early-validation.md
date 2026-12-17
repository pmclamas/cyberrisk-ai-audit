# S01 review before implementation

**Finding 03** · Phase 1, Step 1.2 planning · 2026-12-17 · [Issue #17](https://github.com/pmclamas/cyberrisk-ai-audit/issues/17)

Can an auditor distinguish a privileged account with MFA disabled from one whose MFA state is missing, then explain exactly why a corrective action was closed? Walk through both cases with the [synthetic example](examples/s01-mfa.json) before relying on the proposed design.

The [Roadmap](../governance/development-roadmap.md) §§1–4 places the first complete audit at M06. Its estimates for Phases 1–6 sum to 150–230 hours. Checking the decision path during requirements work exposes ambiguities before they reach the schema, audit engine and reports. The estimate describes planned effort through M06. Savings have not been measured.

## Scope of the exercise

The example uses a single privileged interactive administrator, `MHG-ADM-01`, on `MHG-EHR-LAB` in fictional Meridian Healthcare Group. Assume the synthetic policy `LAB-MFA-v1` applies to this account without exception. Control `C1` requires MFA enforcement for that access. Test `T1` examines the effective setting, including inherited policy. Enrolment alone cannot answer this question. If applicability, exceptions or effective policy are unclear, stop and request clarification.

All times, decisions, reviews, identifiers and records below are simulated. The example uses a candidate check from [Charter](../governance/master-project-charter.md) §§3–5. It defines no product IDs, storage schema, final taxonomy or architecture. It earns no PRS, automated control or release credit. The [coverage procedure](coverage-review.md) remains separate.

## First review the observation

Hide the expected result in each record. Identify the source, scope and value type before deciding whether the control can be tested. The check states come from Charter §5. Their assignment below is a working convention to review in Phase 2.

| Observation | T1 execution | Implementation for this account | Decision |
|---|---|---|---|
| `E1` explicitly reports `false` | `fail` | `missing` | Review a configuration finding. Preserve the observed value. |
| `E0` omits the field, or the value is null | `not_run` | `unknown` | Record an evidence gap. Request a fresh effective policy export. |
| No source artefact | `not_run` | `unknown` | Record explicit absence and request collection. No payload hash exists. |
| Wrong scope, failed integrity check or malformed value | `error` | `unknown` | Reject the input, retain the reason and obtain usable evidence. |
| `E2` explicitly reports `true` | `pass` | `implemented` for the sampled setting | Review the retest against the original action and scope. |

The requirement assessment stays `not_assessed` in every row. A missing field gives no basis for a control violation or a favourable result. Strings such as `"false"` and numbers such as `0` are invalid. Keep check execution, observed configuration, effectiveness, requirement assessment and treatment status separate.

## Follow the simulated audit

| Time on 2026-12-01 UTC | Record | Decision and evidence |
|---|---|---|
| 09:00 | `R1` and `E1` | Run `T1` for `C1` on the scoped account. The effective setting is explicitly false. Preserve the source snapshot and its digest. |
| After initial review | `F1` | A simulated internal auditor confirms the policy applies and links `E1` to `C1`. The finding is limited to this account and setting. |
| Before treatment | `K1` | Link the exposure to `F1`. Consider disclosure of records, unauthorised modification and interruption of access separately. No compromise, disruption or financial loss has been observed. |
| 10:00 | `A1` | Mitigate `K1`. The simulated IAM lead enables enforcement. The action is due 2026-12-03 and remains open for verification. A change record alone cannot close it. |
| 11:00 | `R2` and `E2` | Repeat `T1` against the same asset, account, policy and control after the change. The new snapshot explicitly reports true and identifies `A1`. Preserve `R1` and `E1` unchanged. |
| 11:30 | `P1` | A simulated auditor reviews both observations and closes only `A1`. Keep `F1` in the history. Leave residual risk reassessment pending. |

**Simulated report P1.** At 09:00 the sampled privileged account lacked MFA enforcement. The 11:00 configuration snapshot confirmed enforcement after remediation. The auditor closed A1 at 11:30. This observation covers one setting at one point in time. Operating effectiveness over a period, broader IAM controls and regulatory compliance remain unassessed.

**Backward check.** Start with P1. Its retest reference must resolve to E2 from R2 and back to action A1. Follow A1 to K1, K1 to F1 and F1 to C1 and E1 from R1. Check that the two runs concern the same account, asset, policy version, control and test. Compare the times against the recorded change. A different scope requires a new review. A failed, missing, stale or invalid retest leaves the action open. A passing result without reviewer disposition also leaves it open.

**Alternative report.** Replace the first observation with R0 and E0. Treat it as an alternative initial observation. The export exists but lacks the MFA field. The simulated IAM lead must obtain a complete export before the next assessment. Report the evidence limitation, retain E0 and reassess with a new run. There is no confirmed F1, associated K1, corrective action A1 or closure claim on this path. If the same gap occurs during a retest of an existing finding, keep the earlier finding and action open.

## Check the evidence and its limits

The source is the [versioned example](examples/s01-mfa.json). Its `context` records the synthetic source type, dataset version, simulation flag and scope metadata. The relative file path plus the JSON pointer identifies each original snapshot. Use `/initial/snapshot`, `/alternative/snapshot` and `/retest/snapshot` for E1, E0 and E2 respectively. In this example collection occurs at observation time. When designing the product, distinguish observation time from import time. A recent import could otherwise make old evidence appear current.

For reproducibility, serialise each `snapshot` with sorted keys, compact JSON separators and UTF-8, excluding the enclosing record, digest and expected result. The sample uses only ASCII field names and values. Compare SHA-256 with the corresponding digest in the reviewed revision. A matching digest detects consistency with that reference. It cannot authenticate the source or protect against coordinated edits to both fields. Inspect the revision and the meaning of the evidence independently.

| Review topic | Existing [inventory](coverage-inventory.csv) references |
|---|---|
| Account, scope and policy | `SCN-S01/accounts`, `SCN-S01/ehr`, `SCN-S01/policy`, `SCN-S01/mfa` |
| Integrity and gaps | `AC-08/evidence`, `AC-08/integrity`, `AC-08/provenance`, `RULE-EVIDENCE/absence`, `RULE-EVIDENCE/trust` |
| Finding and impact | `CAP-EVIDENCE/chain`, `SCN-S01/risks`, `SCN-S01/compromise`, `SCN-S01/causality` |
| Action, history and reporting | `MOD-M05/owners`, `MOD-M05/deadlines`, `AC-10/trace-s01`, `AC-10/retest-s01`, `CAP-EVIDENCE/history`, `RULE-AUDIT/workflow` |
| Future product checks | `AC-11/fixtures`, `AC-11/expected`, `RULE-AUDIT/inconclusive` |

These references locate the obligations under discussion. The example covers neither all S01 systems nor an actual product integration.

## Decisions exposed by the exercise

| When | Review and evidence to retain | Responsible role |
|---|---|---|
| Step 1.2 planning and future WP-05 review | Challenge the two reports. Record disagreement, impact and a decision or tracked gap. During Step 1.3, trace accepted requirements in both directions. | Owner and engineer |
| Before the affected architecture approval | Review source ownership, evidence identity and who may close an action. Resolve AI-002 workflow boundaries under BR-007 and D-006 separately. Keep the named AC-14 references unless an approved change records the substitution. | Owner |
| Phase 1 feasibility review | For AC-12, decide whether to authorise a separate small CPU, memory and code/weight licence check. If deferred, record the remaining uncertainty and revisit before model selection. No model was run here. Full evaluation remains in Phase 8. | Owner |
| Phase 2, M02 | Resolve inconclusive evidence, source freshness, policy changes, exceptions, closure authority and risk reassessment. Keep execution and assessment states independent. | Owner and methodology reviewer |
| Phases 3–5, M03–M05 | Reuse both examples as inputs to fixture, relationship and engine reviews. Demonstrate version history, rejection of broken links and preservation of missing evidence in the actual implementation. | Engineer |
| Phase 6, M06 | Run S01 end to end using the implemented services. Trace the report back to its source and compare each outcome with the agreed expectations. Retain the actual evidence for Owner review. | Engineer and Owner |

The [requirements plan](requirements-engineering-plan.md) and [reconciliation register](baseline-reconciliation-register.md) govern open decisions. If a later decision changes an assumption, update the example, tests and affected traces together. Preserve the previous record and rerun the review. Do not silently relax the expected result.

## Reproduce the review

From the repository root, run the [documentation tests](../../scripts/validation/test_s01_walkthrough.py) and the existing coverage checks with the Python standard library.

```sh
python3 -B -m unittest discover -s scripts/validation -p 'test_s01_walkthrough.py' -v
python3 -B -m unittest discover -s scripts/validation -p 'test_*.py' -v
python3 -B scripts/validation/check_requirements_coverage.py --inventory-only
```

A successful walkthrough preserves the E1 failure, explains why E0 cannot establish a finding, and traces the closure back through E2 to A1 and E1. Remove the reviewer, substitute a different account or replay the earlier evidence. Each variation must block closure. A successful test of these examples establishes internal consistency only. The inventory-only result remains `NOT_ASSESSED`. Record review results, unresolved questions and Owner disposition in [Issue #17](https://github.com/pmclamas/cyberrisk-ai-audit/issues/17) and its PR.
