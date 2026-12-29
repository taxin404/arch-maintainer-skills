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

1. MAINTENANCE/NEW-AGENT-PROMPT.md (especially when switching providers)
2. AGENTS.md
2. MAINTENANCE/STATUS.md
3. MAINTENANCE/DECISIONS.md
4. MAINTENANCE/BACKLOG.md
5. Latest entry in MAINTENANCE/WORKLOG.md
6. Relevant SKILL.md files

## Current architecture additions

- arch-maintainer/SKILL.md: broad end-to-end coordinator.
- arch-repository-maintenance/SKILL.md: official Arch and custom repository workflows.
- arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md: package-level record bundled with the main skill.
- AGENTS.md and MAINTENANCE/: provider-neutral repo instructions, state, decisions, backlog, worklog, handoff, and copy-paste new-agent prompt.
- README.md, CONTRIBUTING.md, and CHANGELOG.md updated for broad scope and agent portability.
- aur-workflow is explicitly AUR/local-PKGBUILD scoped, subordinate to arch-maintainer.

## Validation

- Both Actions runs for commit aa5ea17b794dcae5a372e5fbc51f7151dce6a211 passed. Their four main steps succeeded: skill metadata/local links, Python tests, shell syntax, and installer behavior.
- Commits after aa5ea17 must be checked separately. Fetch the current branch head and latest Actions runs before making any validation claim.
- No real package build, install, runtime test, or publication occurred in this documentation pass.

## Immediate next actions

1. Fetch the current branch head and check Actions for that exact SHA.
2. Inspect any failed job details and fix the failure before content expansion.
3. Continue the audit of every SKILL.md and reference for factual accuracy, unsafe instructions, stale policy, and internal contradictions.
4. Review the remaining build-system examples against current Arch specialist guidelines.
5. Test skill installation/discovery in more than one compatible client.
6. Update STATUS, BACKLOG, WORKLOG, and this HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change ownership, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
