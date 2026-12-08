# Contributing Guidelines

## Overview

The CyberRisk & AI Audit Intelligence Platform is an open-source engineering and professional portfolio project.

Contributions must support the approved project scope, engineering principles, security requirements and architectural decisions.

## Engineering Principles

- Understanding before implementation.
- Requirements before code.
- Architecture before technology.
- Evidence over assumptions.
- Security by Design.
- Privacy by Design.
- Testable engineering.
- Traceability by Design.
- Reproducibility.
- Free and open-source product dependencies.
- Documentation as code.
- Continuous learning.

## Project Governance

The Project Owner retains final authority over:

- Product scope and requirements.
- Architectural decisions.
- Technology selection.
- Implementation acceptance.
- Security policy.
- Release decisions.

Significant changes to the approved project baseline require documented change control.

## Development Workflow

The project follows GitHub Flow.

1. Identify or create a GitHub Issue.
2. Define the objective and acceptance criteria.
3. Create a short-lived working branch from main.
4. Implement the proposed changes.
5. Execute applicable local validation and tests.
6. Review the implementation and associated security implications.
7. Create a Pull Request.
8. Execute applicable automated checks.
9. Obtain Project Owner acceptance.
10. Integrate the changes using Squash and Merge.
11. Update relevant documentation and project records.

Direct pushes to the protected main branch are not permitted under normal development operations.

## Branch Naming

Use descriptive branch names with an appropriate prefix.

Examples:

- `feat/risk-assessment`
- `fix/input-validation`
- `docs/audit-methodology`
- `test/evidence-integrity`
- `refactor/control-engine`
- `security/access-control`
- `chore/repository-bootstrap`
- `research/risk-quantification`

## Commit Conventions

The project follows Conventional Commits.

Commit messages must be written in English.

Format:

`type(scope): description`

Examples:

- `feat(risk): implement risk assessment`
- `fix(audit): validate evidence references`
- `docs(governance): document regulatory applicability`
- `test(controls): add validation tests`
- `chore(repo): update repository configuration`

Commits should represent coherent, traceable changes.

Reference related GitHub Issues and requirement identifiers where applicable.

## Pull Requests

Pull Requests must document:

- The objective of the proposed change.
- Related Issues and requirements.
- Changes implemented.
- Architectural considerations.
- Security and privacy implications.
- Tests and validation evidence.
- Known limitations.

Pull Request titles should follow Conventional Commits to support the Squash and Merge strategy.

## Code Review and Acceptance

All material changes must be reviewed before integration.

The project currently operates with a single human engineer and AI-assisted engineering support.

AI-assisted code review does not constitute independent human approval or formal segregation of duties.

The Project Owner must understand, review and accept material changes before integration.

## Testing and Validation

Changes must be accompanied by appropriate validation evidence.

Where applicable, validation should include:

- Unit tests.
- Integration tests.
- Regression tests.
- Security tests.
- Input validation tests.
- Documentation review.

Test failures, untested areas and known limitations must be reported accurately.

Passing existing tests does not automatically demonstrate that all acceptance criteria have been satisfied.

## Security Requirements

Contributions must comply with the repository security policy.

Do not introduce:

- Secrets or credentials.
- Real patient data or personal health information.
- Confidential organisational information.
- Unauthorised third-party material.
- Unreviewed security-sensitive code.
- Unnecessary privileges or insecure configurations.

Security vulnerabilities must be reported according to `SECURITY.md`.

## Dependency Management

New runtime dependencies must be justified and reviewed for:

- Functional necessity.
- Security implications.
- Maintenance status.
- Licensing compatibility.
- Resource requirements.
- Compatibility with the approved architecture.

Product dependencies must comply with the project's free and open-source requirements.

## Architecture Decision Records

Significant architectural decisions must be documented using Architecture Decision Records (ADRs).

ADRs should identify the context, considered alternatives, selected decision, rationale, consequences and status.

## Documentation

Technical documentation, identifiers, source code and commit messages must be written in English.

Documentation must remain consistent with the implemented and validated system.

Planned capabilities must not be presented as implemented functionality.

## AI-Assisted Engineering

AI-generated code and documentation must be treated as untrusted until reviewed and validated.

AI assistance does not transfer engineering accountability away from the Project Owner.

Generated implementations must be understood, tested and assessed for security, privacy, licensing and architectural implications.

## Requirements Traceability

Material changes should preserve traceability between:

- Approved requirements.
- GitHub Issues.
- Architectural decisions.
- Implementation.
- Tests and validation evidence.
- Pull Requests.
- Owner acceptance.

## Licensing

Contributions must be compatible with the project's Apache License 2.0.

Contributors must have the necessary rights to submit their contributions.

Third-party material remains subject to its applicable licensing and redistribution conditions.
