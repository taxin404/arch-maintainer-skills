# Project status

Last updated: 2026-12-29

## Project goal

Build a provider-neutral set of Agent Skills that enables an AI agent to maintain Arch Linux packages across:
- Local PKGBUILDs.
- AUR packages.
- Official Arch Linux packaging repositories.
- Independently operated custom pacman repositories.

The repository must work across skills-compatible AI agents. No single provider, chat history, API, model, or proprietary memory feature is the source of truth.

## Current development state

- Repository: taxin404/arch-maintainer-skills
- Active development branch: feat/aur-skills-v2-overhaul
- Pull request: #1, currently open as a draft at the time of this update.
- Main branch: do not modify or merge without explicit authorization.
- Current focus: expand from an AUR-focused toolkit into a full Arch package-maintenance toolkit and add cross-agent continuity.

## Current architecture

Existing specialist skills cover upstream research, PKGBUILD authoring, package standards, builds, quality review, AUR maintenance, VCS packaging, pacman, AUR helpers, troubleshooting, and AUR workflow coordination.

New entry points added in this development pass:
- arch-maintainer: end-to-end coordinator and default entry point.
- arch-repository-maintenance: official Arch packaging repositories and custom pacman repositories.

Repository-level continuity is defined in AGENTS.md and the MAINTENANCE directory.

## Validation status

The earlier validator, Python tests, shell syntax checks, installer tests, and GitHub Actions workflow were added in the initial overhaul. Their latest result must be checked against the current branch head before reporting CI as green.

The newly added skill instructions are documentation, not a real package build. They still require skill metadata/link validation and factual review against current Arch documentation. No claim of a real Arch package build or runtime test is made by this status file.

## Immediate next actions

1. Update README.md, CONTRIBUTING.md, and CHANGELOG.md for the new repository name, project goal, and new skills.
2. Add and review the package-maintenance record template for use when agents maintain an individual package across sessions.
3. Review the new official/custom repository skill against current devtools man pages.
4. Check the validator and CI against the latest branch commit.
5. Continue the full technical and security audit of every skill and reference.
6. Update this file and HANDOFF.md after each substantial work session.

## Rules for the next agent

Read AGENTS.md first. Do not rely on prior chat history. Do not merge PR #1, modify main, or publish a package/release without explicit authorization. Confirm all Git state and current CI before making claims.
