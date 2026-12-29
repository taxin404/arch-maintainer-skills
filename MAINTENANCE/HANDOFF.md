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
- scripts/validate-skills.py now rejects invalid non-string metadata values; regression tests cover integer, float, null, quoted-number, and mapping cases.

## Validation baseline

Both GitHub Actions runs for commit 0d51f6831aa1fcf4b0e0f269de8d76282ca277ea passed:
- Skill metadata and repository-local link validation.
- Python validator tests.
- Shell syntax checks.
- Installer behavior tests.

Commits made after this baseline must be checked separately. Fetch the current branch head and latest Actions runs before making any validation claim. The constrained YAML parser is not a complete YAML parser and intentionally rejects unsupported forms.

No real package build, installation, runtime test, or publication occurred in this skill-authoring pass.

## Immediate next actions

1. Fetch the actual branch head and Actions results.
2. Continue the factual/security audit of every skill and reference.
3. Review the remaining build-system examples against current Arch specialist guidelines.
4. Test Agent Skills discovery/install in more than one compatible client.
5. Complete remaining P0/P1/P2 backlog items.
6. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change ownership, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
