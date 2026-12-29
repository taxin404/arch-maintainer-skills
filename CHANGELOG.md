# Changelog

## Unreleased — skills architecture refresh

- Reorganized the original nine broad/overlapping skills into eleven focused, independently discoverable skills.
- Added dedicated upstream source research and troubleshooting workflows.
- Separated package standards from PKGBUILD authoring and build execution.
- Clarified the difference between the upstream software license and the license for PKGBUILD/packaging-source files.
- Replaced the installer's hard-coded skill list with automatic top-level SKILL.md discovery.
- Added safe, opt-in symlink refresh behavior; existing real files and directories are never overwritten.
- Corrected the repository installation URL to `taxin404/aur-skills`.
- Added metadata/link validation, installer smoke tests, and GitHub Actions CI.
- Updated guidance to emphasize current primary sources, non-root builds, source provenance, and explicit authorization for AUR publishing/ownership changes.

## Unreleased — ArchWiki research and packaging-depth pass

- Added an ArchWiki coverage map covering the AUR core, makepkg/PKGBUILD lifecycle, metadata, clean chroots, helpers, pacman safety, signing, reproducibility, and the specialist topics linked by the Arch package-guidelines index.
- Added focused on-demand references for AUR policy/maintainer lifecycle, package-source licensing, clean chroot builds, build-system recipes, package auditing, VCS maintenance, and AUR helper safety.
- Corrected AUR package-source licensing guidance to distinguish the upstream software license from the packaging-source license and document current 0BSD/REUSE practices.
- Expanded AUR rules for -bin naming, maintainer/co-maintainer attribution, request cooldowns, adoption semantics, direct dependencies, and VCS commit policy.
- Added cross-links from core skills to specialist references for progressive disclosure.
