# Repository Security Baseline

## Document Control

| Attribute | Value |
|---|---|
| Document ID | SEC-REPO-001 |
| Version | 1.0 |
| Assessment date | 2026-12-08 |
| Document date | 2026-12-09 |
| Owner | Pedro Lamas |
| Document status | Owner approved |
| Approval date | 2026-12-09 |
| Development step | 0.4.16 |

## 1. Purpose and Scope

This document records the approved repository security baseline, observed security configuration, behavioural validation results and outstanding assurance activities.

It does not constitute a comprehensive security audit, certification or assurance of regulatory compliance.

## 2. Assessment Methodology

Evidence is classified according to its provenance:

| Evidence class | Description |
|---|---|
| E1 | Configuration or metadata retrieved directly from GitHub |
| E2 | Owner-provided technical execution output |
| E3 | Owner confirmation or attestation |
| E4 | Static documentation or configuration inspection |

Evidence classes describe provenance rather than a universal ranking of assurance strength.

Control configuration and operational effectiveness must be assessed separately.

## 3. Verified Repository Configuration

Assessment date: 2026-12-08.

The branch protection requirements described below apply to the default branch, main, as targeted by
repository ruleset 29025478.

| Control | Observed configuration | Evidence |
|---|---|---|
| Default branch | main | E1 |
| Branch protection | Active | E1 |
| Ruleset | 29025478 | E1 |
| Pull Requests | Required | E1 |
| Allowed merge method | Squash | E1 |
| Linear history | Required | E1 |
| Force push protection | Configured | E1 |
| Branch deletion protection | Configured | E1 |
| Review conversation resolution | Required | E1 |
| Bypass actors | None configured | E1 |
| Mandatory independent approvals | Zero | E1 |
| Automatic source branch deletion | Enabled and observed | E1 |

Configuration verification does not independently establish the effectiveness of every control.

## 4. Owner-confirmed Security Configuration

The following measures were confirmed by the Project Owner. Their individual configuration was not independently retrieved through the GitHub integration.

- Dependency graph.
- Dependabot alerts.
- Dependabot security updates.
- Secret scanning.
- Push protection.
- Private vulnerability reporting.
- Two-factor authentication.
- Secure storage of recovery codes.
- SSH key review.
- Personal access token review.
- Integration permissions reviewed for least privilege.

Evidence classification: E3.

Sensitive account configuration, credentials, recovery codes and private keys must not be included in repository documentation.

## 5. Behavioural Security Tests

| Test ID | Objective | Result | Evidence |
|---|---|---|---|
| RST-001 | Working branch creation permitted | PASS | E2 |
| RST-002 | Working branch commit and publication permitted | PASS | E1, E2 |
| RST-003 | Pull Request creation permitted | PASS | E1 |
| RST-004 | Authorised Squash Merge permitted | PASS | E1 |
| RST-005 | Automatic remote source branch deletion | PASS | E1 |
| RST-006 | Direct push to protected branch rejected | Not executed | Pending |
| RST-007 | Force push to protected branch rejected | Not executed | Pending |
| RST-008 | Protected branch deletion rejected | Not executed | Pending |
| RST-009 | Unresolved review conversations prevent merge | Not executed | Pending |

### Execution Summary

- Planned tests: 9.
- Executed tests: 5.
- Passed tests: 5.
- Failed tests: 0.
- Not executed: 4.
- Test execution coverage: 55.56%.
- Pass rate among executed tests: 100%.

These results must not be interpreted as complete branch protection assurance.

## 6. Local Repository Security Validation

The following results refer to the Repository Bootstrap assessment performed on 2026-12-08.

They represent historical validation evidence associated with the accepted repository baseline f5ac547.

| Validation | Result | Evidence |
|---|---|---|
| Ignore policy checks | 11/11 PASS | E2 |
| Git attribute checks | 7/7 PASS | E2 |
| Final newline regression | 16/16 PASS | E2 |
| Staged whitespace validation | PASS | E2 |
| License integrity | PASS | E2 |
| Git object integrity | Exit code 0 | E2 |
| Preliminary secret-pattern search | No matches | E2 |
| Issue template selector | 5/5 PASS | E3 |
| EditorConfig functional validation | Pending | — |
| Independent YAML parsing | Pending | — |
| Pull Request template functional validation | Pending | — |

The preliminary secret-pattern search is limited to the patterns explicitly inspected. It is not a comprehensive secret scanning assessment.

Git ignore rules do not constitute an independent security boundary.

## 7. Residual Limitations

The project currently operates with a single human engineer.

Owner Acceptance is a procedural governance control rather than an independently enforced human approval requirement.

The absence of configured bypass actors is not proof that privileged repository administrators cannot modify the ruleset.

The negative branch protection tests remain outstanding.

Potentially destructive tests must be conducted within an authorised disposable environment. Results from an equivalent test environment do not independently establish enforcement against the production repository's main branch.

## 8. Deferred Security Controls

The following capabilities require subsequent evaluation or implementation:

- Automated Continuous Integration.
- Required status checks.
- Code scanning.
- Commit signing policy.
- Comprehensive secret detection.
- Application-level dependency and vulnerability management.
- Runtime security testing.

These capabilities must not be represented as implemented or validated until appropriate evidence exists.

## 9. Review and Maintenance

The baseline must be reassessed following significant changes to repository settings, permissions, dependencies or development workflows.

Control effectiveness assessments must retain the test objective, expected result, observed result, evidence source and known limitations.

## 10. References

- [Repository Governance Policy](repository-governance.md)
- [Repository Bootstrap Report](repository-bootstrap-report.md)
- [Security Policy](../../SECURITY.md)
- [Repository Ruleset 29025478](https://github.com/pmclamas/cyberrisk-ai-audit/rules/29025478)
- [Pull Request #2](https://github.com/pmclamas/cyberrisk-ai-audit/pull/2)
