# Project status

Last updated: 2026-12-29

## Project goal

Build a provider-neutral set of Agent Skills that enables AI agents to maintain Arch Linux packages across local PKGBUILDs, the AUR, official Arch Linux packaging repositories, and independently operated custom pacman repositories. The project must remain independent of any single AI provider, model, API, conversation history, or proprietary memory feature.

## Current development state

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Active branch: feat/aur-skills-v2-overhaul
- Pull request: #1, open as a draft; it has not been merged.
- Main branch: untouched by this work; do not modify or merge without explicit authorization.
- Current phase: internal implementation and documentation are complete; final CI must pass after the Skills CLI installation smoke test, then external promotion gates remain.

## Architecture

- \`arch-maintainer\`: sole default full-lifecycle orchestrator.
- \`arch-repository-maintenance\`: official Arch packaging Git repositories and custom pacman binary repositories.
- \`aur-workflow\`: subordinate AUR/local-PKGBUILD router.
- Specialists cover source research, PKGBUILD authoring, package standards, builds, quality review, AUR maintenance, VCS packaging, pacman, AUR helpers, and troubleshooting.

Longer details live in each skill's \`references/\` directory:
- \`aur-pkgbuild/references/build-systems.md\`: Autotools, CMake, Meson, Python PEP 517, Go, Rust, Node.js/npm, Java.
- \`aur-pkgbuild/references/specialized-packages.md\`: Electron, modern .NET vs Mono, DKMS, precompiled kernel modules, fonts, web apps, non-free software, security-sensitive packages.
- \`aur-pkgbuild/references/worked-examples.md\`: stable source, VCS, prebuilt binary, split, and service-package walkthroughs (illustrative; not directly buildable).
- Other references cover clean chroots, AUR lifecycle/policy, helper safety, package standards, archive audits, and VCS versioning.

## Project continuity

- \`AGENTS.md\`: provider-neutral contributor/agent rules.
- \`MAINTENANCE/STATUS.md\`: current status.
- \`MAINTENANCE/DECISIONS.md\`: durable decisions.
- \`MAINTENANCE/BACKLOG.md\`: acceptance criteria and open gates.
- \`MAINTENANCE/WORKLOG.md\`: append-only evidence log.
- \`MAINTENANCE/HANDOFF.md\`: handoff to another agent/session.
- \`MAINTENANCE/NEW-AGENT-PROMPT.md\`: provider-neutral bootstrap prompt.
- \`MAINTENANCE/MONITORING.md\`: manual review cadence; no automated monitor is claimed.
- \`MAINTENANCE/RELEASE-CHECKLIST.md\`: release and promotion-readiness checks.
- \`arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md\`: template bundled with the main skill.

## Work completed in this pass

- Completed internal review of every skill and reference for safety, command semantics, scope boundaries, and routing consistency.
- Corrected npm package-stage behavior so the simple example is offline and transitive dependency preparation is explicitly staged/reviewed.
- Added five worked packaging scenarios with non-runnable placeholder URLs and checksum values.
- Added a manual monitoring cadence and explicitly stated that no automation is active.
- Added a release checklist separating collection release from Arch/AUR package publication.
- Clarified exact \`pkgctl repo create\` effects and authentication/authorization boundaries.
- Updated Skills CLI documentation for \`--all\`, selected-agent targeting, and the distinction between file installation and client loading.
- Added a GitHub Actions Skills CLI smoke test targeting Claude Code and OpenCode directories, checking skill frontmatter and a bundled reference.
- Recorded the router/specialist/reference boundary in DECISIONS.md.
- Reconciled BACKLOG.md and WORKLOG.md with completed work and outstanding external gates.

## Validation status

- CI includes Agent Skills metadata/local-link validation, Python regression tests, shell syntax checks, installer behavior tests, and a Skills CLI copy/install smoke test using Node.js 22.20.
- Push run 52473209322 and pull-request run 52473216074 both passed on commit `b811288cb6389352ffdb7d56bdd0be43ee728e93`, including the corrected Skills CLI smoke test. A subsequent continuity-file-only commit triggers fresh runs; verify those against the exact live branch head before promotion.
- The CLI smoke test verifies Skills CLI installation to the documented directory layouts only. It does not launch Claude Code or OpenCode or prove their runtime skill discovery/behavior.
- The local environment has Node.js 22.16 and no installed coding-agent clients, so actual client loading in two clients remains unverified.
- The validator intentionally implements a constrained YAML/Markdown subset, not full YAML/CommonMark; renderer-specific heading fragment IDs are not validated.
- An independent human Arch packager/Package Maintainer review of privileged official repository creation/promotion/retirement remains outstanding.
- Repository description/topics still need a manual GitHub Settings update.
- No Arch package was built, installed, runtime-tested, or published in this skills-authoring pass.

## Next actions

1. Verify push and pull-request CI against the exact latest branch head after this continuity update, including the CLI smoke test.
2. Obtain actual client loading/invocation evidence from Claude Code and OpenCode or other compatible clients.
3. Obtain independent review of pkgctl repository creation, AUR-to-official promotion, and official-to-AUR retirement.
4. Update repository description/topics in GitHub Settings → General.
5. Only after the external gates and PR review are satisfied, decide whether to merge and publish a tagged collection release.

## Safety and publication

PR #1 remains open and draft. Do not merge it, change \`main\`, create a release/tag, or publish packages to AUR/official Arch/custom repositories without the required explicit authorization. Do not perform official repository transitions, ownership changes, or public issue actions without verified permissions and explicit approval.
