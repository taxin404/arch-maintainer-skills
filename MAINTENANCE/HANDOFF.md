# Next-agent handoff

Last updated: 2026-12-29

## Project

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Active branch: feat/aur-skills-v2-overhaul
- Pull request: https://github.com/taxin404/arch-maintainer-skills/pull/1
- PR #1 is open as a draft and not merged at the last check.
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
- AUR/pacman/helper/source/VCS workflows received targeted safety and correctness fixes.
- Package archive audit now documents safe, unprivileged bsdtar extraction.
- makepkg --syncdeps and audit-tool installation now have explicit system-change approval gates.
- Provider-neutral project continuity and new-agent bootstrap files are in MAINTENANCE/.

## Validation

- Both Actions runs for commit 155842a207402b7f84e2c23b8288ee94e456974d passed.
- The latest code commit when this handoff was written was 6ecd6f418d1382ed36666c7af26caa8913ac3857. Two runs were in progress then; fetch the current branch head and exact Actions outcomes before making a green-CI claim.
- The validator is a constrained YAML/Markdown subset, not a complete YAML or CommonMark implementation.
- No real package build, installation, runtime test, or publication occurred in this documentation/skills audit.

## Immediate next actions

1. Fetch the actual branch head and Actions results for that exact SHA.
2. Continue the full line-by-line audit of all skills and references.
3. Test skill loading in at least two compatible AI clients.
4. Update GitHub repository description/topics manually: Settings → General → Description. Current description still says AUR-focused. Suggested description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
5. Add worked examples for stable source, VCS, binary, split, and service packages.
6. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change ownership, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
