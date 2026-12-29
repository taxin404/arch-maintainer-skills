# Changelog

## v1.0.0 — 2026-12-29

First public release: 13 provider-neutral Agent Skills for Arch Linux package maintenance across local PKGBUILDs, the AUR, official Arch packaging repositories, and custom pacman repositories.

### Full Arch package maintenance and cross-agent continuity

- Added low-resource maintenance guidance and an optional GitHub Actions template that builds reviewed PKGBUILDs in a disposable Arch Linux container, uploads logs/artifacts, and keeps publication credentials and AUR pushes out of CI. It distinguishes container builds from devtools clean chroots and explains the AUR/GitHub mirror boundary.

- Added worked package-maintenance scenarios for stable source, VCS, prebuilt binary, split, and service packages; all examples are explicitly illustrative and non-buildable until verified for a real upstream project.
- Added a manual project/package monitoring cadence and a release/promotion-readiness checklist without claiming that automated monitoring is configured.
- Clarified `pkgctl repo create` authentication and side effects, and tightened Skills CLI installation documentation for all-agent and client-specific targeting.

- Renamed the project identity from aur-skills to arch-maintainer-skills to reflect its broader scope.
- Added arch-maintainer as the default end-to-end coordinator for local PKGBUILDs, AUR, official Arch packaging repositories, and custom pacman repositories.
- Added arch-repository-maintenance for official Arch Git packaging workflows and independently operated custom binary repositories.
- Added provider-neutral project instructions and durable continuity files so different AI agents can continue work without relying on conversation history or vendor memory.
- Added a package-level maintenance record template for repeatable handoffs between sessions, agents, and human maintainers.
- Rewrote the README and contribution guidance for the renamed project and broader scope.

### Skills architecture refresh

- Reorganized the original broad/overlapping skills into focused, independently discoverable skills.
- Added dedicated upstream source research and troubleshooting workflows.
- Separated package standards from PKGBUILD authoring and build execution.
- Clarified the difference between the upstream software license and the license for PKGBUILD/packaging-source files.
- Replaced the installer's hard-coded skill list with automatic top-level SKILL.md discovery.
- Added safe, opt-in symlink refresh behavior; existing real files and directories are never overwritten.
- Added metadata/link validation, installer smoke tests, and GitHub Actions CI.
- Updated guidance to emphasize primary sources, non-root builds, source provenance, and explicit authorization for remote publishing/ownership changes.

### ArchWiki research and packaging-depth pass

- Added an ArchWiki coverage map covering AUR policy, makepkg/PKGBUILD lifecycle, metadata, clean chroots, helpers, pacman safety, signing, reproducibility, and specialist package topics.
- Added focused on-demand references for AUR policy/maintainer lifecycle, package-source licensing, clean chroot builds, build-system recipes, package auditing, VCS maintenance, and AUR helper safety.
- Corrected AUR package-source licensing guidance to distinguish the upstream software license from the packaging-source license and document current 0BSD/REUSE practices.
- Expanded AUR rules for binary package naming, maintainer/co-maintainer attribution, request semantics, adoption behavior, direct dependencies, and VCS commit policy.
- Added cross-links from core skills to specialist references for progressive disclosure.
