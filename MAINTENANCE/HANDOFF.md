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
- aur-vcs/SKILL.md and references distinguish native makepkg VCS handlers from manual VCS retrieval.
- Node.js npm tarball example uses one consistent source filename and a cache under $srcdir.
- Official Arch workflow includes repository creation and official-to-AUR retirement with explicit authorization gates.
- Provider-neutral state, new-agent prompt and package-level maintenance record live in the repository.

## Validation baseline

Both GitHub Actions runs for commit 452274dce4860fcb4be7ffc4731f5b0fad041fcd passed the full workflow:
- Skill metadata/local-link validation.
- Python regression tests.
- Shell syntax.
- Installer behavior.

Both runs for commit a815664d84ee4ab6938bb01dc9c921349dd3bd23 also passed after correcting VCS selector examples.

The newest Node.js cache update is commit b99d8be054000986b7073dc7a5cc69be14208888. Its two Actions runs were queued at the last check. Fetch the current branch head and verify its exact run results before making a green-CI claim.

The validator is a constrained YAML/Markdown implementation, not full YAML/CommonMark; it does not validate renderer-specific heading IDs.

No real Arch package build, installation, runtime test, or publication occurred in this documentation audit.

## Immediate next actions

1. Fetch the current branch head and verify both Actions results for that exact SHA.
2. Continue the full factual/security audit of all skills and references.
3. Independently re-check current permissions/side-effects for pkgctl repo creation and pkgctl aur drop-from-repo before treating them as production-ready workflows.
4. Test skill discovery and loading in at least two compatible AI clients.
5. Add worked examples for stable-source, VCS, binary, split, and service packages.
6. Update GitHub repository description/topics manually in Settings → General. Suggested description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
7. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change package ownership, perform official package transitions, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
