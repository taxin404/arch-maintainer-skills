# Project status

Last updated: 2026-12-29

## Project goal

Build a provider-neutral set of Agent Skills that enables AI agents to maintain Arch Linux packages across:
- Local PKGBUILDs.
- AUR packages.
- Official Arch Linux packaging repositories.
- Independently operated custom pacman repositories.

The project must work across skills-compatible agents and must not depend on one provider, chat history, API, model, or proprietary memory feature.

## Current development state

- Repository: taxin404/arch-maintainer-skills
- Active development branch: feat/aur-skills-v2-overhaul
- Pull request: #1, open as a draft at the last GitHub check.
- Main branch: do not modify or merge without explicit authorization.
- Current focus: full Arch package-maintenance architecture, cross-agent continuity, and technical validation.

## Current architecture

Existing specialist skills cover upstream research, PKGBUILD authoring, package standards, builds, quality review, AUR maintenance, VCS packaging, pacman, AUR helpers, troubleshooting, and AUR workflow coordination.

New entry points:
- arch-maintainer: end-to-end coordinator and default entry point.
- arch-repository-maintenance: official Arch packaging repositories and custom pacman repositories.

Cross-agent continuity:
- AGENTS.md: provider-neutral instructions for any agent working in this repository.
- MAINTENANCE/STATUS.md: current project state.
- MAINTENANCE/DECISIONS.md: durable architecture and policy decisions.
- MAINTENANCE/BACKLOG.md: prioritized work and acceptance criteria.
- MAINTENANCE/WORKLOG.md: append-only record of changes and evidence.
- MAINTENANCE/HANDOFF.md: next-agent instructions.
- arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md: portable record for an individual package repository.

## Completed in the current development pass

- Renamed project/repository identity to arch-maintainer-skills (the package-maintenance skill names remain intentionally AUR-prefixed where they cover AUR-specific tasks).
- Added the arch-maintainer orchestrator.
- Added official/custom repository maintenance guidance.
- Added repository-level continuity files and a package-level continuity template.
- Updated README.md, CONTRIBUTING.md, CHANGELOG.md, and the main skill for provider-neutral operation and package handoffs.
- Cross-checked selected pkgctl/devtools commands against current Arch manual pages.

## Validation status

- Earlier individual GitHub Actions runs for the new skill and continuity files completed successfully.
- Runs for branch commit 3271182a3522d5862353e6ec90228fb778073fb3 were in progress at the last check; re-check the exact latest branch head before making a green-CI claim.
- The full validator/test suite still needs confirmation on the final, current branch head.
- This work changes skill instructions and documentation; no real PKGBUILD was built, installed, or runtime-tested.

## Immediate next actions

1. Confirm validator, Python tests, shell syntax checks, and installer tests on the latest branch head.
2. Confirm GitHub Actions for the exact latest commit.
3. Audit every SKILL.md and reference for command correctness, obsolete policy, unsafe advice, conflicting instructions, and broken links.
4. Review all language/build-system examples against current Arch specialist package guidelines.
5. Test skills discovery/installation with more than one compatible agent or CLI.
6. Update this status, worklog, backlog, and handoff after each substantive task.

## Rules for the next agent

Read AGENTS.md and the MAINTENANCE files first. Do not rely on prior chat history. Work on the feature branch only. Do not merge PR #1, modify main, or publish a package/release without explicit authorization. Confirm actual Git state and current CI before making claims.
