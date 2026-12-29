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
