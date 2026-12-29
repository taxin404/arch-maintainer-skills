# Next-agent handoff

Last updated: 2026-12-29

## Project

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Active branch: feat/aur-skills-v2-overhaul
- Pull request: https://github.com/taxin404/arch-maintainer-skills/pull/1
- PR #1 was open as a draft at the last confirmed check.
- Work on the feature branch only. Do not merge or modify main without explicit user authorization.

## Objective

Build a provider-neutral Agent Skills toolkit for maintaining packages across local PKGBUILDs, AUR, official Arch packaging repositories, and custom pacman repositories. The Git repository and its continuity files are the durable source of truth; do not depend on prior chat or model memory.

## Read first

1. MAINTENANCE/NEW-AGENT-PROMPT.md when switching providers or sessions.
2. AGENTS.md
3. MAINTENANCE/STATUS.md
4. MAINTENANCE/DECISIONS.md
5. MAINTENANCE/BACKLOG.md
6. Newest MAINTENANCE/WORKLOG.md entry
7. Relevant SKILL.md files

## Current architecture additions

- arch-maintainer/SKILL.md: broad end-to-end coordinator.
- arch-repository-maintenance/SKILL.md: official Arch and custom repository workflows.
- arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md: package-level record bundled with the main skill.
- AGENTS.md and MAINTENANCE/: provider-neutral repo instructions, state, decisions, backlog, worklog, handoff, and bootstrap prompt.
- README.md, CONTRIBUTING.md, and CHANGELOG.md updated for broad scope and agent portability.
- aur-workflow is explicitly AUR/local-PKGBUILD scoped, subordinate to arch-maintainer.
- scripts/validate-skills.py enforces string-valued Agent Skills metadata, with regression tests.
- aur-pkgbuild/references/build-systems.md reviewed for CMake, Meson, Python, Go, Rust, Node.js, and Java examples.
- arch-repository-maintenance/SKILL.md reviewed against current pkgctl/devtools and repo-add manuals, including build, version-check, release, and signature behavior.

## Validation baseline

GitHub Actions has completed successfully for the recent content-audit commits:
- 87a10f7a14984382157b77116bedb91f97273868
- a6003612089afb2c51f5eeeaa887828f63230b44
- f0b7def85bf204077c8cc3c48d86d48c8189cfd9
- 6c4f28c81254461b99a8527a731307f7c0ebac86

The latest Go package example and worklog/status changes require a fresh check. Fetch the actual branch head and confirm both Actions runs for that exact SHA before making a current green-CI claim.

The metadata validator uses a constrained YAML subset, not a full YAML implementation. It rejects unsupported syntax.

No real package build, installation, runtime test, or publication occurred in this skills-audit pass.

## Immediate next actions

1. Fetch the actual branch head and check Actions for that exact SHA.
2. Inspect any failed job details and fix them.
3. Continue auditing remaining skills and references for factual accuracy, security, stale policy, and contradictions.
4. Review remaining specialist topics (Electron, .NET, DKMS, kernel modules, web applications, fonts, proprietary software, and others).
5. Test Agent Skills discovery/install in more than one compatible client.
6. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change ownership, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
