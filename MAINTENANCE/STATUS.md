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
- Pull request: #1, open as a draft at the last confirmed check.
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
- MAINTENANCE/NEW-AGENT-PROMPT.md: copy-paste bootstrap prompt for a different AI provider or session.
- arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md: package-level record bundled with the main skill.

## Completed in the current development pass

- Renamed project/repository identity to arch-maintainer-skills; AUR-prefixed skill names remain where they describe AUR-specific capabilities.
- Added the arch-maintainer orchestrator.
- Added official/custom repository maintenance guidance.
- Added provider-neutral repository instructions and durable state files.
- Bundled the package-level continuity template inside the arch-maintainer skill so it survives skill-only installation.
- Updated README.md, CONTRIBUTING.md, CHANGELOG.md, and main skill handoff guidance.
- Scoped aur-workflow as an AUR/local-PKGBUILD router below the broader arch-maintainer entry point.
- Replaced the Rust cargo fetch placeholder target with a command that derives the installed rustc host triple.
- Cross-checked selected pkgctl/devtools and Rust/Python packaging guidance against current Arch documentation.

## Validation status

- Both GitHub Actions runs for commit 0d51f6831aa1fcf4b0e0f269de8d76282ca277ea completed successfully. The workflow reported success for skill metadata/local links, Python validator tests (including new string-type regression cases), shell syntax checks, and installer behavior.
- Earlier intermediate commits exposed broken test fixtures; those fixtures were corrected and the subsequent checks passed. Do not treat those intermediate failures as current, but keep the history in WORKLOG.md.
- Any commits made after 0d51f trigger new checks. Always fetch the current branch head and verify its exact Actions conclusion before making a green-CI claim.
- No real PKGBUILD was built, installed, or runtime-tested during this documentation/skill-authoring pass.

## Immediate next actions

1. Confirm GitHub Actions for the exact latest branch commit after the continuity updates.
2. Audit every SKILL.md and reference for command correctness, obsolete policy, unsafe advice, conflicting instructions, and broken links.
3. Review all language/build-system examples against current Arch specialist package guidelines.
4. Test skill discovery/installation with more than one compatible agent or CLI.
5. Update this status, worklog, backlog, and handoff after each substantive task.

## Rules for the next agent

Read AGENTS.md and the MAINTENANCE files first. Do not rely on prior chat history. Work on the feature branch only. Do not merge PR #1, modify main, or publish a package/release without explicit authorization. Confirm actual Git state and current CI before making claims.
