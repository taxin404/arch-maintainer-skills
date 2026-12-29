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
- README.md, CONTRIBUTING.md, and CHANGELOG.md updated for broad scope and agent portability.
- aur-workflow is explicitly AUR/local-PKGBUILD scoped, subordinate to arch-maintainer.
- scripts/validate-skills.py enforces string-valued Agent Skills metadata, with regression tests.
- AUR/pacman/helper/source/VCS workflows received targeted safety and correctness fixes.

## Validation

- Both Actions runs for commit 46b62961f70bb3f55a2cb256c662d0d120aad8b1 passed.
- Both Actions runs for commit c62473010eb0803b8009f60481f31ca336054ad0 passed.
- Commits after c624730 and before the latest current head have their own run statuses; fetch the actual current branch head and both Actions results before making any current CI claim.
- The validator uses a constrained YAML subset, not a complete YAML parser.
- No real package build, installation, runtime test, or publication occurred in this documentation/skills audit.

## Immediate next actions

1. Fetch the actual branch head and check Actions for that exact SHA.
2. Improve Markdown link validation for reference-style links, nested parentheses, and local anchors, with regression tests. Keep limitations explicit.
3. Finish the complete safety/factual audit of all skills and references, particularly quality, installer, AUR maintenance, pacman, helper, troubleshooting, VCS, and source research.
4. Test Agent Skills discovery/install in more than one compatible client.
5. Add worked examples for stable source, VCS, binary, split, and service packages.
6. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change ownership, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
