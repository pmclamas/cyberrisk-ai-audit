# Repository Governance Policy

## Document Control

| Attribute | Value |
|---|---|
| Document ID | GOV-REPO-001 |
| Version | 1.0 |
| Date | 2026-12-09 |
| Owner | Pedro Lamas |
| Document status | Owner approved |
| Approval date | 2026-12-09 |
| Development phase | Phase 0 |
| Development step | 0.4.16 |

## 1. Purpose

This document defines the repository governance model for the CyberRisk & AI Audit Intelligence Platform.

Its purpose is to ensure controlled development, traceability, secure engineering, reproducibility and explicit acceptance of material changes.

## 2. Repository Identity

| Attribute | Approved value |
|---|---|
| Repository | pmclamas/cyberrisk-ai-audit |
| Visibility | Public |
| License | Apache-2.0 |
| Default branch | main |
| Target product release | v1.0.0 |
| Branching model | GitHub Flow |
| Commit convention | Conventional Commits |
| Integration method | Squash and Merge |

Repository: https://github.com/pmclamas/cyberrisk-ai-audit

The target product release does not represent an existing software release.

## 3. Governance Authority

The Project Owner retains final authority over product scope, architecture, technology selection, implementation acceptance and release decisions.

AI-assisted engineering and review support the development process but do not constitute independent human approval or formal segregation of duties.

Material changes require documented Owner Acceptance before integration.

## 4. Change Management

Changes must follow the approved GitHub Flow process:

1. Identify or create a GitHub Issue.
2. Define objectives and measurable acceptance criteria.
3. Create a short-lived working branch from main.
4. Implement the approved changes.
5. Execute applicable validation procedures.
6. Review the proposed change set.
7. Create a Pull Request.
8. Obtain Owner Acceptance.
9. Integrate using Squash and Merge.
10. Verify the integrated baseline and update project records.

Direct pushes to the protected main branch are prohibited.

Detailed contribution requirements are maintained in [CONTRIBUTING.md](../../CONTRIBUTING.md).

## 5. Branch Protection

The default branch must be protected through the approved repository ruleset.

The governance baseline requires:

- Pull Request-based integration.
- Squash-only merge strategy.
- Linear commit history.
- Protection against force pushes.
- Protection against branch deletion.
- Resolution of review conversations before integration.
- No configured bypass actors.

Mandatory independent review approvals are not configured because the project currently operates with a single human engineer.

Owner Acceptance remains a mandatory procedural control and must not be confused with a technically enforced independent approval requirement.

## 6. Requirements Traceability

Material changes must preserve applicable relationships between:

- Approved requirements.
- GitHub Issues.
- Architecture Decision Records.
- Working branches.
- Commits.
- Validation evidence.
- Pull Requests.
- Owner Acceptance.
- Integrated baselines.

The absence of an approved definitive requirements baseline must be explicitly acknowledged when applicable.

## 7. Documentation Governance

Technical documentation must be version-controlled and written in English.

The GitHub repository is the authoritative source for technical documentation, configuration and implementation history.

The Project Management Office maintains project status, governance decisions, risks, acceptance records and references to technical evidence.

The Engineering Knowledge Base maintains learning records, technical reflections and interview preparation material.

Documentation must distinguish proposed, approved, implemented, tested and validated work.

## 8. Security and Data Governance

Repository activities must comply with [SECURITY.md](../../SECURITY.md) and the [Repository Security Baseline](repository-security-baseline.md).

Healthcare reference implementation data must be synthetic.

Credentials, confidential information and real patient records must not be committed to the repository.

## 9. Exceptions and Deviations

Exceptions to the approved governance baseline require documented rationale, risk consideration and Owner Acceptance.

Temporary exceptions must identify their intended duration or review conditions.

Deviations must not be silently incorporated into the project baseline.

## 10. Review and Maintenance

This policy must be reviewed when significant changes occur to repository configuration, project governance, architectural requirements or the development operating model.

Changes to this document must follow the approved change management process.

## 11. References

- [Contribution Guidelines](../../CONTRIBUTING.md)
- [Security Policy](../../SECURITY.md)
- [Repository Security Baseline](repository-security-baseline.md)
- [Repository Bootstrap Report](repository-bootstrap-report.md)
- [Repository Ruleset 29025478](https://github.com/pmclamas/cyberrisk-ai-audit/rules/29025478)
