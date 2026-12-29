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
- aur-pkgbuild/references/build-systems.md: common build systems and offline/dependency staging cautions.
- aur-pkgbuild/references/specialized-packages.md: Electron, modern .NET vs Mono, DKMS, kernel modules, fonts, web apps, non-free software, security-sensitive package types.
- AGENTS.md and MAINTENANCE/: provider-neutral repo instructions, state, decisions, backlog, worklog, handoff, and bootstrap prompt.
- README.md, CONTRIBUTING.md, CHANGELOG.md, and PR #1 updated for the full provider-neutral scope.
- scripts/validate-skills.py validates the supported Agent Skills metadata subset and common inline/reference-style local Markdown links.

## Validation baseline

Both GitHub Actions runs for commit 26ea9d8dd8913b5f128435c5e106c26bbb93dcc8 passed:
- Skill metadata and repository-local link validation.
- Python validator tests, including new link parser regression tests.
- Shell syntax checks.
- Installer behavior tests.

Commits after 26ea9 must be checked separately. Fetch the current branch head and latest Actions runs before making a validation claim.

The validator is intentionally limited:
- YAML frontmatter support is a constrained subset, not a complete YAML parser.
- Markdown link checking covers common inline/image links and reference definitions, but not all CommonMark or raw HTML forms.
- Local fragments are retained for path checks; heading slug IDs are not checked because renderers differ.

No real package build, installation, runtime test, or publication occurred in this documentation/skills audit.

## Immediate next actions

1. Fetch the current branch head and confirm Actions for that exact SHA.
2. Add malformed/unterminated frontmatter tests, then inspect the constrained YAML parser for any further false acceptance.
3. Continue the full factual/security audit of every SKILL.md and reference, especially aur-quality, installer, source research, troubleshooting, pacman, AUR helper and maintainer workflows.
4. Test Skills CLI discovery and loading in more than one compatible agent/client.
5. Add worked examples for stable source packages, VCS packages, binary packages, split packages, and services.
6. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change ownership, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
