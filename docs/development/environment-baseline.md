# Development Environment Baseline

| Field | Value |
|---|---|
| Document ID | ENV-BASE-001 |
| Version | 1.0 |
| Owner | Pedro Lamas |
| Assessment period | 2026-12-09 to 2026-12-11 |
| Status | Owner approved |
| Approval date | 2026-12-11 |
| Integration issue | #5 |
| Reference commit | `b7ff3a1506c9ec11e765e7fbf99c24ecd0ece305` |

## 1. Purpose and scope

This point-in-time baseline covers the individual Ubuntu development workstation, not a production deployment or a security certification. Versions and resource measurements are historical observations, not mandatory pins or minimum requirements. The application stack has not been selected.

## 2. Host resources and operating system

| Resource | Observed baseline |
|---|---|
| CPU | Intel Core i5-1235U, x86_64, 10 cores, 12 logical CPUs |
| Memory | 16 GB nominal; approximately 14.8 GiB recognised, 9.0 GiB available at inspection |
| Storage | 476.9 GiB NVMe device; ext4 root, 358 GiB available, 19% utilisation reported |
| Swap | 4 GiB swap file |
| OS | Ubuntu 26.04.1 LTS, amd64 |
| Kernel | 7.0.0-48-generic |
| Boot/storage protection | UEFI; Secure Boot reported enabled, shim validation disabled; LUKS-backed root volume |
| Virtualisation | VT-x, KVM modules and device observed; VM execution not verified |

The workstation is expected to support moderate backend, database, reporting and risk simulation workloads. Local inference and concurrent containers or VMs require resource budgeting. These are planning judgements, not measured performance or capacity guarantees.

## 3. Toolchain inventory

| Tool | Observed version |
|---|---|
| Git | 2.53.0 |
| OpenSSH | 10.2p1 |
| OpenSSL | 3.5.5 |
| Python system interpreter | 3.14.4 |
| pip | 25.1.1 |
| Node.js / npm | 24.21.0 / 11.19.0 (user-level NVM) |
| Go | 1.27.1 (user-level installation) |
| Docker CLI / Compose | 29.10.1 / 5.8.1 |
| VS Code | 1.150.0 (updated from 1.149.1 during assessment) |
| Codex CLI | 0.170.0 |
| GCC / G++ / Make | 15.2.0 / 15.2.0 / 4.4.1 |
| curl / wget / jq | 8.18.0 / 1.25.0 / 1.8.1 |

The initial CLI inventory covered 44 entries: 22 available and 22 not detected in the assessed PATH. Optional quality/security utilities were not selected or installed as project dependencies. Python standard-library imports including venv, ensurepip, sqlite3, ssl, hashlib, json and tomllib succeeded; the externally managed marker was present. Docker service was active/enabled, but daemon access was denied to the engineering user; server version was not established. Tool authenticity and vulnerability status were not independently verified.

## 4. Workspace and isolation — WS-DEC-001

Owner approved progressive workspace isolation on 2026-12-10. Use an independent repository workspace, ordinary non-root operations, project-level dependency isolation when a stack is selected, and risk-driven containers or VMs. A virtual environment is not a security sandbox. Preserve the system-managed Python installation. Version-control dependency manifests; exclude installed dependencies and generated local artefacts before their introduction.

The inspected workspace was user-owned, with mode 775 for workspace and Git metadata directories, umask 0002 and a user-private primary group. No extended/default ACLs were reported for the four inspected directories; this is not a comprehensive access audit. Retention of these permissions was accepted in context. No application manifests or dependency environments were detected. Ignore rules for future dependency artefacts require review before use.

## 5. Git and SSH

Approved rules GS-R01–10: prefer narrow configuration scopes; explicitly configure commit identity; exclude credentials from remotes; protect private keys; never bypass host verification; disable agent forwarding unless justified; use non-root routine operations; follow repository governance; distinguish authentication from signing; document and validate changes.

Git uses a global configured identity and default initial branch main, SSH origin and main tracking origin/main. Prefer explicit fast-forward-only updates. The inspected SSH directory and private key modes were 700 and 600 respectively; agent forwarding was disabled. A strict-host-checking authentication test recognised the expected account, and remote main matched the local reference at assessment. Independent host-key provenance and exact accepted client key were not established. Commit signing remains deferred under repository governance.

## 6. Editor — VSC-DEC-001

Owner approved editor-neutral standards on 2026-12-10. EditorConfig declares portable conventions; Git attributes govern Git file handling; independent validation is required for assurance. VS Code is a development tool, not a mandatory product dependency. Preserve exclusion of personal .vscode configuration; review any future shared executable configuration before versioning. Use minimal justified extensions, granular Workspace Trust, explicit Git staging and narrow setting scopes (VSC-R01–12).

Default profile, single-folder workspace, Settings Sync off, individual CyberRisk trust (not the whole Projects directory). Approved changes to parent repository detection (prompt), status bar visibility (true) and VS Code telemetry (off) were owner-reported implemented. Extension auto-updates retained; automatic tasks off and Smart Commit off were observed defaults. Third-party telemetry and extension security were not comprehensively assessed.

The 17-extension experimental inventory on 2026-12-11 comprised Continue 2.0.0, Prettier 12.4.0, Container Tools 2.5.3, Docker 2.0.0, Kubernetes Tools 2.0.0, Python Debugger 2026.6.0, Python 2026.14.0, Pylance 2026.4.1, Python Environments 1.46.0, Jupyter Keymap 1.1.2, Jupyter Renderers 1.3.0, Jupyter 2025.9.1, Jupyter Cell Tags 0.1.9, Jupyter Slideshow 0.1.6, Dev Containers 0.489.0, YAML 2.0.0 and VS Code Icons 13.0.0. EditorConfig 0.18.2 was subsequently reported installed; no complete post-install inventory was supplied. Continue configuration review is deferred to Step 0.6.

## 7. File conventions and residual assurance

UTF-8, LF, final newline, trailing whitespace removal except Markdown, four-space default indentation, two-space JSON/YAML indentation and Makefile tabs are declared in .editorconfig. Git attributes normalise text to LF and classify listed binary formats. Git normalisation is not a final newline enforcement mechanism. EditorConfig installation does not demonstrate functional effectiveness. See [validation report](environment-validation.md) for deferred tests and open findings.
