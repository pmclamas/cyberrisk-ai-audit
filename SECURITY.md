# Security Policy

## Security Commitment

The CyberRisk & AI Audit Intelligence Platform adopts Security by Design, Privacy by Design, least privilege, defence in depth and evidence-based security assessment as core engineering principles.

Security considerations are integrated throughout the software development lifecycle.

## Supported Versions

The project is currently under initial development.

| Version | Support Status |
|---|---|
| v1.0.0 | Planned — not yet released |
| Unreleased development snapshots | No formal support commitment |

Supported release versions will be identified when the first stable release becomes available.

## Reporting a Vulnerability

Security vulnerabilities should be reported privately through the repository's GitHub Security tab using the private vulnerability reporting mechanism.

Do not disclose suspected vulnerabilities through public GitHub Issues, Pull Requests or discussion threads.

A vulnerability report should include, where appropriate:

- Affected component or version.
- Vulnerability description.
- Potential security impact.
- Steps required to reproduce the issue safely.
- Relevant sanitised logs or supporting evidence.
- Suggested remediation, if available.

Reports must not contain real credentials, personal information, patient records or confidential third-party information.

## Vulnerability Handling

Reported vulnerabilities will be assessed according to their potential impact, exploitability, affected components and available remediation options.

The intended vulnerability handling process includes:

1. Report acknowledgement.
2. Initial triage and validation.
3. Impact and severity assessment.
4. Remediation planning.
5. Implementation of corrective measures.
6. Security testing and verification.
7. Coordinated disclosure, where appropriate.

As an independently maintained portfolio project, the platform does not currently guarantee specific response or remediation service levels.

## Authorised Security Testing

Security testing must be conducted exclusively within authorised and controlled environments.

Testing must not target real healthcare organisations, third-party production systems or infrastructure without explicit authorisation.

Researchers must avoid unnecessary disruption, unauthorised data access and disclosure of sensitive information.

## Data Protection

Meridian Healthcare Group (MHG) is a fictional reference organisation.

All healthcare reference implementation data must be synthetic.

The following information must never be committed to the repository:

- Real patient records or personal health information.
- Confidential organisational information.
- Production credentials.
- API keys and access tokens.
- Private cryptographic keys.
- Unauthorised proprietary datasets.

## Secure Development

The project adopts the following secure development practices as engineering requirements. Their implementation
and validation status will be documented throughout the development lifecycle:

- Controlled changes through protected branches and Pull Requests.
- Human review of security-relevant changes.
- Input validation and secure configuration.
- Dependency management and vulnerability monitoring.
- Appropriate automated testing.
- Secret detection and prevention.
- Evidence provenance and traceability.
- Documented architectural and security decisions.

The implementation and effectiveness of individual security controls must be supported by appropriate evidence.

## AI Security

AI-generated content and code must be treated as untrusted until reviewed and validated.

Future AI components will be assessed for relevant security risks, including prompt injection, sensitive information disclosure, unsafe outputs, excessive privileges and insufficient human oversight.

AI-specific security controls will be documented as the platform evolves.

## Security Limitations

This platform is an educational and professional portfolio project.

It is not currently intended for production healthcare environments, clinical decision-making or formal regulatory certification.

The absence of identified vulnerabilities does not constitute evidence that the platform is free of vulnerabilities.

## Policy Maintenance

This policy will be reviewed and updated as the architecture, threat model, dependencies and release status evolve.
