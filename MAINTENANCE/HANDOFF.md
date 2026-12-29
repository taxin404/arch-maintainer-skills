# Next-agent handoff

Last updated: 2026-12-29

## Project

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Active branch: feat/aur-skills-v2-overhaul
- Pull request: https://github.com/taxin404/arch-maintainer-skills/pull/1
- PR #1 remains open as a draft and is not merged.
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
- aur-vcs/SKILL.md and references: native makepkg VCS handlers vs manually fetched VCS sources.
- AGENTS.md and MAINTENANCE/: provider-neutral repo instructions, state, decisions, backlog, worklog, handoff, and bootstrap prompt.
- AUR, pacman, helper, source, VCS, build and quality instructions received targeted safety/correctness changes.
- Official Arch workflow includes public repository creation and official-to-AUR retirement flows, both with explicit authorization gates.

## Validation baseline

Both GitHub Actions runs for commit db48d5e32d0b1172124c03b7a12dee3e92ef200f passed:
- Skill metadata and repository-local link validation.
- Python regression tests, including inline-code link exclusion.
- Shell syntax checks.
- Installer behavior tests.

Both runs for commits 4e96c1ace722bc36d8477f058e6204a74a6571a4 and dacd43ed4fa809976f166cb7337c8e36e140d02b also passed for official repository creation and retirement additions.

Commits after db48d5 must be checked separately. Fetch the current branch head and Actions results before making a green-CI claim.

The validator is a constrained YAML/Markdown implementation, not full YAML/CommonMark. It does not validate renderer-specific heading anchor IDs.

No real Arch package build, installation, runtime test, or package publication occurred in this documentation audit.

## Immediate next actions

1. Fetch the current branch head and verify the latest Actions runs for that exact SHA.
2. Finish auditing every skill and reference for command accuracy, policy, safety, and contradictions.
3. Re-check current Arch semantics and permissions for pkgctl repo creation and pkgctl aur drop-from-repo.
4. Test skill discovery and loading in at least two compatible AI clients, not just CLI syntax.
5. Add worked examples for stable-source, VCS, binary, split, and service packages.
6. Update GitHub repository description/topics manually in Settings → General. Suggested description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
7. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change package ownership, perform official package transitions, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
