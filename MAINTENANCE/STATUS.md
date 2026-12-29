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

- Added a low-resource maintenance path: package research, recipe authoring, source verification, static validation, and .SRCINFO work can remain local while compilation is delegated to a trusted remote Arch builder.
- Added a provider-neutral remote-build decision guide, a copyable optional GitHub Actions template using a disposable Arch Linux container, and regression tests for key safety properties.
- Documented that AUR itself does not run GitHub Actions, a separate GitHub mirror is needed for that adapter, remote container builds are not devtools clean-chroot builds, and the build workflow never publishes to AUR.
- Documented the limited eligibility of Arch's official build.archlinux.org offload service.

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

- Current feature-branch head: `a2124566e1a1a069acfee6bd1f94f42e5f370811`.
- Push run [52490214238](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52490214238) and pull-request run [52490219629](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52490219629) both passed on that exact head.
- CI covers Agent Skills metadata/local links, Python regression tests (including remote-build template safety tests), shell syntax, installer behavior, and Skills CLI file-placement tests for Claude Code and OpenCode. It does not prove every target client loads the skills.
- Actual OpenCode discovery/invocation was tested separately: `arch-maintainer` loaded from the OpenCode `.agents/skills/` directory and routed a planning-only AUR review to the expected specialist skills. This does not establish package-build correctness.
- Separate real-package mirror run [52488567547](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52488567547) retrieved and verified the bclone Git source, completed Go compilation, and created `bclone 1.76.2-1`. The archive audit then failed because the workflow passed `namcap -e depends`, which the installed Namcap 3.6.0 environment rejected with `Rule 'depends' does not exist`. The success-only package artifact was therefore not uploaded or inspected.
- The template in this branch now forwards the container script on stdin, installs Git before VCS source retrieval, and runs Namcap with the installed version's default package rules. Regression tests cover those exact behaviors; both repository CI events pass on the current head.
- Independent human review of privileged official-repository creation/promotion/retirement remains outstanding.
- No package was installed, runtime-tested, signed, or published as part of this skills-authoring pass. The separate mirror build is container-build evidence only, not a devtools clean-chroot build.

## Next actions

1. Apply the corrected template to the separate bclone test mirror, rerun the workflow, and inspect the package archive plus audit/environment artifacts.
2. Obtain an independent Arch packager/Package Maintainer review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo`.
3. Keep PR #1 in draft until those remaining gates and the owner's final review are satisfied.

## Safety and publication

PR #1 remains open and draft. Do not merge it, change \`main\`, create a release/tag, or publish packages to AUR/official Arch/custom repositories without the required explicit authorization. Do not perform official repository transitions, ownership changes, or public issue actions without verified permissions and explicit approval.
