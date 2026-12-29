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
- aur-vcs/SKILL.md and references distinguish native makepkg VCS handlers from manual VCS retrieval; Git selectors are mutually exclusive and pinned inputs prefer content checksums when supported.
- Node.js/npm example defines the upstream package filename consistently and keeps cache state under $srcdir.
- Official Arch workflow covers repository creation, promotion decision gates, and official-to-AUR retirement; all public transitions require role/permission checks and explicit approval.
- Provider-neutral continuity files and new-agent bootstrap prompt are maintained in Git.

## Latest audit update

- Completed a targeted fact/safety review of AUR maintenance, pacman operations, AUR helpers, source research, VCS guidance, troubleshooting, package quality, and build/clean-chroot instructions.
- Corrected the README build prerequisites to include `base-devel` for `makepkg` and `devtools` for `pkgctl`/clean chroots.
- Documented that `paccache` is supplied by `pacman-contrib` and that `paccache -d` is a dry run.
- Archive-level `namcap` is now ordered after safe first-contact inspection because its dependency rule invokes `ldd`; unknown/adversarial archives can use `namcap -e depends` for the initial pass.
- Official repository role gates are repository-specific: Package Maintainer for `extra`, Developer for `core`; the `extra` promotion popularity/exception rules and `pkgrel +1` recommendation are documented in `arch-repository-maintenance/SKILL.md`.
- Corrected a false statement about `makepkg --noprepare`: current makepkg supports it to skip `prepare()`. Clarified that `--nobuild` still runs `prepare()`.
- Relevant primary sources and exact changes are recorded in the newest WORKLOG entry. Both push and PR Actions runs passed for commit `046af1aed2678366cfd855a70e8a250e173ef430` (52469519733 and 52469523420). Check CI for any newer branch head before relying on validation claims.

## Latest documentation update

- README.md places `sudo pacman -Syu devtools` directly below the project scope, before the skill catalog and install instructions.
- This is a prerequisite for the Arch workflows using `pkgctl` or clean chroots, not for installing/reading the skills or simpler direct `makepkg` workflows.
- The update is based on `devtools(7)` and `pkgctl(1)`. The parent commit before this documentation update was `40e7ac4a6ea863519e3986f273ae34bab7e6900b`; verify the final branch head and its Actions result before relying on a green-CI claim.

## Validation baseline

GitHub Actions for commit `046af1aed2678366cfd855a70e8a250e173ef430` completed successfully:
- Push run: 52469519733.
- Pull-request run: 52469523420.
- Checks: Agent Skills metadata/local links, Python regression tests, shell syntax, and installer behavior.

Check the exact current branch head before making a fresh green-CI claim.

The validator is a constrained YAML/Markdown implementation, not full YAML/CommonMark; it does not validate renderer-specific heading IDs.

No real Arch package build, installation, runtime test, or publication occurred in this documentation audit.

## Immediate next actions

1. Continue the remaining factual/security audit: review aur-workflow/references/archwiki-coverage.md, arch-maintainer/SKILL.md, and consistency of orchestration/routing across the full skill set.
2. Obtain an independent review of pkgctl repo creation, AUR-to-official promotion, and pkgctl aur drop-from-repo permissions/side effects before treating those workflows as ready for actual execution.
3. Test skill discovery and loading in at least two compatible AI clients.
4. Add worked examples for stable source, VCS, binary, split, and service packages.
5. Update GitHub repository description/topics manually in Settings → General. Current description still says AUR-focused. Suggested description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
6. Update STATUS, BACKLOG, WORKLOG, and HANDOFF after substantive work.

## Safety

Do not merge PR #1, modify main, push packages to AUR/official Arch/custom repositories, change package ownership, perform official package transitions, or publish releases without explicit authorization. Do not store tokens, private keys, passwords, or other secrets in continuity files.
