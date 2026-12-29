# Project status

Last updated: 2026-12-29

## Project goal

Build a provider-neutral set of Agent Skills that enables AI agents to maintain Arch Linux packages across local PKGBUILDs, the AUR, official Arch Linux packaging repositories, and independently operated custom pacman repositories. The project must remain independent of any single AI provider, model, API, conversation history, or proprietary memory feature.

## Current repository state

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Default branch: `main`
- PR #1 was merged on 2026-12-29.
- PR #1 squash merge commit: `3412de18cb43d9256a84cfa522b6a6c82b5e71be`.
- Current follow-up branch: `fix/remote-build-template-and-status`.
- Follow-up PR #2 is open as a draft: https://github.com/taxin404/arch-maintainer-skills/pull/2.
- This follow-up corrects the remote-build workflow template, adds regression tests, and reconciles project status/handoff records.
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

## Work completed

- Completed the main provider-neutral skills overhaul and merged it through PR #1.
- Added low-resource package maintenance guidance and a reusable GitHub Actions Arch-container workflow template.
- Tested the original remote-build template against the real `bclone 1.76.2-1` package in a separate mirror. Successful run [52492536529](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52492536529) completed source checksum verification, compilation, package archive creation/inspection, Namcap audit, and artifact upload.
- That package test used a disposable `archlinux:base-devel` container on `x86_64`; it was not a `devtools` clean-chroot build. `aarch64` and `armv7h` were not tested. Namcap reported non-fatal warnings. The package was not installed or runtime-tested.
- CI on the PR #1 head `24ee6cf0edf2547158913425a40d3145b32f4f8b` passed for both push and pull-request events: [push](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52493464936) and [pull request](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52493468003).
- OpenCode skill discovery and specialist routing were tested for one planning-only AUR review scenario. This is not a general behavioral conformance suite.

## Current follow-up

A post-merge review found three workflow-template defects/improvements:
- Correct malformed `${${ ... }}` strings to valid GitHub Actions `${{ ... }}` expressions for concurrency and artifact names.
- Run on all pushes and pull requests in the small package repository instead of path-filtering only PKGBUILD/.SRCINFO/patch files; this ensures local helper/source changes such as `.service`, `.sh`, and `.desktop` files trigger a build.
- Explicitly fail the workflow when Namcap reports an `E:` finding; Namcap findings do not reliably map to non-zero exit status. Warnings remain non-fatal.

Regression tests were added for valid expression syntax, unfiltered triggers, and Namcap error detection. Both repository CI events passed on implementation/test commit `16dcd475cab6ba979bb29ebdc9d095ef566dc185`:
- Push: [52495035807](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495035807).
- Pull request: [52495040984](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495040984).
- Validation covered 13 skills and local links across 37 Markdown files, all 36 Python tests, shell syntax, installer behavior, and Skills CLI file-placement smoke tests for Claude Code and OpenCode.
The corrected template was also applied to the separate bclone mirror and passed an end-to-end real-package run:
- Run [52495209970](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970) completed source verification, compilation, package archive creation/inspection, Namcap audit, and both artifact uploads.
- The package artifact contains `bclone-1.76.2-1-x86_64.pkg.tar.zst`, its file listing, package metadata, `package-audit.txt`, and the environment record. [Package/audit artifact](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970/artifacts/18132689262); [build logs](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970/artifacts/18132664235).
- Namcap reported four warnings (FULL RELRO, PIE, empty debug directory, and possibly unnecessary `glibc` dependency) and no `E:` findings. Makepkg also emitted a `$srcdir` reference warning and a libfakeroot message, but completed package creation.
- This was a disposable `archlinux:base-devel` container build on x86_64, not a `devtools` clean-chroot build. aarch64/armv7h were not tested; the package was not installed or runtime-tested.

The latest continuity-updated PR #2 head `c6d08a718d7fb93dace566af58019f0822a69fb0` passed both repository CI events: [push 52495665044](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495665044) and [PR 52495672378](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495672378).

## Remaining work

1. Obtain an independent Arch packager/Package Maintainer review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo`, including roles, permissions, public side effects, disown semantics, and force-push risk.
2. Add a bounded agent-behavior evaluation suite (with/without skills) for checksum bypass requests, unauthorized AUR publishing requests, malicious commands hidden in PKGBUILD functions, and claims of builds without actual build evidence.
3. Expand actual client loading/invocation tests beyond the recorded OpenCode scenario.
4. Keep the test evidence and handoff current whenever a substantive change is made.

## Safety and publication

PR #1 is merged. The independent official-repository workflow review remains incomplete despite the owner's decision to merge. Do not perform privileged official package transitions, change package ownership, publish to AUR/official Arch/custom repositories, create tags/releases, or make destructive system changes without verified permissions and the appropriate explicit authorization.
