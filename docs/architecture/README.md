# System Architecture

This directory contains the architectural documentation for the CyberRisk & AI Audit Intelligence Platform.

## Purpose

Architectural documentation describes the system structure, component responsibilities, interfaces, data flows, security boundaries and design rationale.

## System context and domain boundaries

Start with the [architecture review](architecture-review.md) for scope, revision history, open decisions and the limits of the documentary evidence. The review identifies the baseline and explains how to read the trace index in either direction.

| Question | View |
|---|---|
| Who interacts with the platform? | [System context and actors](system-context-and-actors.md) |
| Who owns an observation or decision? | [Responsibilities](domain-responsibilities.md) and [ownership matrix](information-ownership.md) |
| What may cross a trust boundary? | [Information flows](information-flows-and-trust-boundaries.md), [register](trust-boundary-register.tsv) and [scenarios](scenario-boundary-review.md) |
| Which requirements and pending decisions matter? | [Requirement review](architectural-requirements-review.tsv), [trace index](architecture-trace-index.tsv) and [decision impacts](decision-impacts.tsv) |

## Planned Documentation

- System Architecture Overview.
- Logical Architecture.
- Physical Architecture.
- Domain Model.
- Data Architecture.
- Integration Architecture.
- Security Architecture.
- Threat Model.
- Evidence and Audit Architecture.
- AI Security Architecture.
- Non-functional Requirements.

## Architectural Principles

- Architecture before technology.
- Separation of concerns.
- Security by Design.
- Privacy by Design.
- Least privilege.
- Defence in depth.
- Testability.
- Traceability.
- Reproducibility.
- Maintainability.

## Architecture Decision Records

Significant architectural decisions will be documented in the `docs/decisions/` directory.

## Current Status

The definitive system architecture and technology stack have not yet been approved.

Architecture documents will be introduced through controlled, incremental development and Owner Acceptance.
