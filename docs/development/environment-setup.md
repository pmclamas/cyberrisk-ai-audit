# Development Environment Setup

| Field | Value |
|---|---|
| Document ID | ENV-SETUP-001 |
| Version | 1.0 |
| Owner | Pedro Lamas |
| Date | 2026-12-11 |
| Status | Owner approved |
| Approval date | 2026-12-11 |
| Integration issue | #5 |

## 1. Prerequisites

Use a supported Linux development environment, Git and an SSH client. VS Code is the reference editor; equivalent editors are allowed. Consult [environment baseline](environment-baseline.md) for observed versions, not required version pins. Obtain tools through reviewed distribution channels; verify installation provenance and apply security updates through normal host maintenance. Do not install application runtimes or optional extensions solely because they appear in the baseline.

## 2. Repository access

Configure a GitHub account with appropriate repository permissions, MFA and a protected SSH key. Verify the server host key against an authoritative GitHub source before establishing new trust. Never disable host verification as a troubleshooting shortcut. Never place private keys or tokens in repository files or remote URLs.

For an authorised contributor with SSH access:

```bash
mkdir -p "$HOME/Projects"
cd "$HOME/Projects"
git clone git@github.com:pmclamas/cyberrisk-ai-audit.git
cd cyberrisk-ai-audit
git status --short --branch
```

Do not clone over an existing workspace. Review configuration scopes and set an appropriate commit identity if needed. Follow [repository governance](../governance/repository-governance.md) for all changes. For an existing clean main branch:

```bash
git switch main
git fetch --prune origin
git pull --ff-only origin main
```

Stop on divergence or unexpected local changes; investigate rather than force-resetting history.

## 3. Editor setup

Open the repository root in the chosen editor. Review the content before granting workspace trust; do not trust a broad parent directory merely for convenience. For VS Code, keep automatic tasks disabled and review extensions before installation. If dedicated EditorConfig support is needed, review the publisher, source, permissions and installed version, then install through the approved extension channel. Reference installation command:

```bash
code --install-extension EditorConfig.EditorConfig
```

Reload the editor if needed. Installation is not proof of rule enforcement. Preserve the repository .editorconfig and .gitattributes. Use independent checks when creating or changing files. Personal preferences belong outside the repository. Recommended VS Code user preferences, accepted for the reference workstation, include:

```json
{
  "git.openRepositoryInParentFolders": "prompt",
  "workbench.statusBar.visible": true,
  "telemetry.telemetryLevel": "off"
}
```

Merge these properties into existing settings only if appropriate; do not overwrite unrelated configuration. Settings may affect other projects. Back up personal settings outside the repository before changes. Telemetry settings do not guarantee that third-party extensions cease network activity.

## 4. Dependency and data isolation

Do not install project packages into system-managed Python. Introduce project-local environments and dependency manifests only after stack approval; review ignore rules before generating dependency artefacts. Container or VM adoption must be justified by requirements and risk. Do not grant Docker group membership or use elevated privileges simply to bypass access restrictions. Keep credentials, private configuration, raw local evidence and all real healthcare data out of the public repository. Use synthetic data exclusively.

## 5. Routine validation and maintenance

Use explicit staging and review; inspect diffs before commit. Typical read-only checks:

```bash
git status --short --branch
git diff --check
git diff --cached --check
git fsck --full --no-dangling
```

Review tool updates for drift before reproducing earlier assessments. Check changed text artefacts against repository conventions using independent validation. The checks above do not establish security or complete file-policy compliance. Do not execute arbitrary repository tasks or unreviewed AI-generated commands. Review open findings in [environment validation](environment-validation.md) before introducing higher-risk workloads.
