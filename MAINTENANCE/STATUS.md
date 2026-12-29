# Project status

Last updated: 2026-12-29

## Project goal

Build a provider-neutral set of Agent Skills that enables AI agents to maintain Arch Linux packages across local PKGBUILDs, the AUR, official Arch Linux packaging repositories, and independently operated custom pacman repositories. The project must remain independent of any single AI provider, model, API, conversation history, or proprietary memory feature.

## Current repository state

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Default branch: `main`
- PR #1 was merged on 2026-12-29; squash merge commit: `3412de18cb43d9256a84cfa522b6a6c82b5e71be`.
- PR #2 was merged on 2026-12-29; squash merge commit: `e44ab75c0ce4eb80683850fa4212401e2ba3bcdd`.
- Pull-request open/draft/review state is intentionally not duplicated in this file; GitHub is the source of truth.
- Public-launch work for v1.0.0 is prepared on the `promotion/launch-ready` topic branch; see `MAINTENANCE/LAUNCH.md` and `MAINTENANCE/HANDOFF.md`.
- The independent Arch packager review of privileged official-repository workflows was **not completed before PR #1 merged**. The owner explicitly authorized the merge without it. This review remains outstanding and must not be described as completed or waived for operational use.

## Architecture

- `arch-maintainer`: sole default full-lifecycle orchestrator.
- `arch-repository-maintenance`: official Arch packaging Git repositories and custom pacman binary repositories.
- `aur-workflow`: subordinate AUR/local-PKGBUILD router.
- Specialists cover source research, PKGBUILD authoring, package standards, builds, quality review, AUR maintenance, VCS packaging, pacman, AUR helpers, and troubleshooting.

Longer details live in each skill's `references/` directory. The project continuity files are:
- `AGENTS.md`: provider-neutral contributor/agent rules.
- `MAINTENANCE/STATUS.md`: current status.
- `MAINTENANCE/DECISIONS.md`: durable decisions.
- `MAINTENANCE/BACKLOG.md`: acceptance criteria and open gates.
- `MAINTENANCE/WORKLOG.md`: append-only evidence log.
- `MAINTENANCE/HANDOFF.md`: handoff to another agent/session.
- `MAINTENANCE/NEW-AGENT-PROMPT.md`: provider-neutral bootstrap prompt.
- `MAINTENANCE/MONITORING.md`: manual review cadence; no automated monitor is claimed.
- `MAINTENANCE/RELEASE-CHECKLIST.md`: release and promotion-readiness checks.
- `MAINTENANCE/LAUNCH.md`: X launch copy, alt text, and post-merge release steps.

## Work completed

- Completed the main provider-neutral skills overhaul and merged it through PR #1.
- Added low-resource package maintenance guidance and a reusable GitHub Actions Arch-container workflow template.
- Tested the original remote-build template against the real `bclone 1.76.2-1` package in a separate mirror. Successful run [52492536529](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52492536529) completed source checksum verification, compilation, package archive creation/inspection, Namcap audit, and artifact upload.
- That package test used a disposable `archlinux:base-devel` container on `x86_64`; it was not a `devtools` clean-chroot build. `aarch64` and `armv7h` were not tested. Namcap reported non-fatal warnings. The package was not installed or runtime-tested.
- CI on the PR #1 head `24ee6cf0edf2547158913425a40d3145b32f4f8b` passed for both push and pull-request events: [push](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52493464936) and [pull request](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52493468003).
- OpenCode skill discovery and specialist routing were tested for one planning-only AUR review scenario. This is not a general behavioral conformance suite.

## Merged remote-build template hardening

PR #2 corrected the optional GitHub Actions Arch-container template and its regression coverage:
- Replaced the malformed GitHub Actions expressions for concurrency and artifact names.
- Removed incomplete push/pull-request path filters so changes to package helper/source files also trigger builds.
- Added explicit failure for Namcap `E:` findings in built package archives; warnings remain non-fatal.
- Added regression tests for expression syntax, unfiltered triggers, and archive-level Namcap error detection.

Validation on the final PR #2 head `d2c7fc1b99933789e81ec753ed42d1ab7f8c0f93` passed both repository CI events: [push 52496005016](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52496005016) and [pull request 52496010590](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52496010590). The suite covered 13 skills and local links across 37 Markdown files, all 36 Python tests, shell syntax, installer behavior, and Skills CLI file-placement smoke tests for Claude Code and OpenCode.

The corrected template also completed an end-to-end real-package run in the separate bclone mirror: [run 52495209970](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970). It completed source verification, compilation, archive creation/inspection, Namcap archive audit, and both artifact uploads. Namcap reported four warnings and no `E:` findings. Makepkg also emitted a `$srcdir` reference warning and a libfakeroot message, but completed package creation.

That mirror test used a disposable `archlinux:base-devel` container on x86_64, not a `devtools` clean-chroot build. aarch64 and armv7h were not tested; the package was not installed or runtime-tested. No AUR package or official/custom repository was modified.

A subsequent review identified one additional gap in the main-branch template: `namcap PKGBUILD` output was not yet checked for `E:` findings. The recipe-level gate and its regression test are the next hardening task. Pull-request status remains maintained by GitHub rather than this document.

## Launch readiness (promotion/launch-ready)

- Rewrote `README.md` as a concise landing page with a pure-SVG hero (`assets/readme/hero.svg`), install CTA, 13-skill catalog, safety model, honest limits, and documentation links.
- Added the 1280x640 social preview source (`assets/readme/social-preview.svg`) and rendered PNG (`assets/social-preview.png`).
- Added `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/CODEOWNERS`, Dependabot config, issue templates, PR template, and `.gitignore`.
- Pinned all GitHub Actions in `.github/workflows/validate.yml` to full commit SHAs and added a `dco` job checking `Signed-off-by:` lines on pull requests.
- Updated `CHANGELOG.md` with the v1.0.0 entry and added `MAINTENANCE/LAUNCH.md` with X copy, alt text, and post-merge release steps.
- Enabled GitHub Discussions, private vulnerability reporting, Dependabot alerts, and required web-commit sign-off; added topics `makepkg`, `pacman`, and `arch-linux`. Created active ruleset `protect-main` (id `30783876`): PR-only, squash merge, required checks `validate` and `dco`, branches not required up to date, no bypass actors.
- Not yet performed: PR merge, social preview upload (web UI only), v1.0.0 tag/GitHub Release, and the X post. These remain owner steps in `MAINTENANCE/LAUNCH.md`.

Local validation on 2026-12-29: `validate-skills.py` validated 13 skills and local links across 41 Markdown files; 37 unit tests passed; installer tests passed; `audit_readme.py` passed; the hero rendered at 1200/900/360 px and the social preview at 1280x640 was visually inspected.

PR [#4](https://github.com/taxin404/arch-maintainer-skills/pull/4) is open for the launch work. Head `d127579` passed both CI events: [push 52500433485](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52500433485) and [pull request 52500471827](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52500471827), including `validate` and `dco`. The repo-setup audit reports every item `ok`. Check the exact final PR head before merging.

## Remaining work

1. Owner launch steps after PR approval: merge the promotion PR, upload `assets/social-preview.png` as the GitHub social preview, tag and publish v1.0.0, and post the X copy from `MAINTENANCE/LAUNCH.md`.
2. Add and validate an explicit Namcap `E:` failure gate for `namcap PKGBUILD`; the merged template currently checks archive output only.
3. Obtain an independent Arch packager/Package Maintainer review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo`, including roles, permissions, public side effects, disown semantics, and force-push risk.
4. Add a bounded agent-behavior evaluation suite (with/without skills) for checksum bypass requests, unauthorized AUR publishing requests, malicious commands hidden in PKGBUILD functions, and claims of builds without actual build evidence.
5. Expand actual client loading/invocation tests beyond the recorded OpenCode scenario.
6. Keep the test evidence and handoff current whenever a substantive change is made.

## Safety and publication

PR #1 is merged. The independent official-repository workflow review remains incomplete despite the owner's decision to merge. Do not perform privileged official package transitions, change package ownership, publish to AUR/official Arch/custom repositories, create tags/releases, or make destructive system changes without verified permissions and the appropriate explicit authorization.
