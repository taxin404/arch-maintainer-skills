# Next-agent handoff

Last updated: 2026-12-29

## Project state

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Default branch: `main`
- PR #1 was merged on 2026-12-29.
- Merge commit: `3412de18cb43d9256a84cfa522b6a6c82b5e71be`.
- Current follow-up branch: `fix/remote-build-template-and-status`.
- Follow-up PR #2 is open as a draft: https://github.com/taxin404/arch-maintainer-skills/pull/2.
- Keep changes on the follow-up branch. Do not merge another PR, tag, release, or publish without the appropriate owner authorization.

## Objective and architecture

This is a provider-neutral Agent Skills toolkit for end-to-end Arch Linux package maintenance: local PKGBUILDs, AUR, official Arch packaging Git repositories, and custom pacman binary repositories.

- `arch-maintainer/SKILL.md` is the sole full-lifecycle orchestrator.
- `arch-repository-maintenance/SKILL.md` covers official Arch and custom binary repositories.
- `aur-workflow/SKILL.md` is a subordinate AUR/local-PKGBUILD router.
- Specialist skills own focused procedures; longer detail belongs in each skill's `references/` directory.
- `MAINTENANCE/` is the durable project continuity record.

## Current follow-up changes

Files changed so far:
- `aur-build/templates/github-actions-arch-build.yml`
  - Fixed the three malformed GitHub Actions expressions used by concurrency and artifact naming.
  - Removed incomplete push/PR path filters so local sources and helper files also trigger builds.
  - Added explicit failure when Namcap reports an `E:` error; warnings remain non-fatal.
- `tests/test_remote_build.py`
  - Added regression tests for valid GitHub expressions, all-change triggers, and Namcap error detection.
- `MAINTENANCE/STATUS.md`
  - Corrected the stale PR #1/main-branch state and recorded that the independent reviewer did not complete their review before the owner-authorized merge.
- `MAINTENANCE/BACKLOG.md`
  - Kept the independent Arch review open and added a bounded agent-behavior evaluation task.
- These changes are on the follow-up branch and must not be described as merged or CI-passed until verified.

## Prior validation evidence

- PR #1 CI passed on its exact head `24ee6cf0edf2547158913425a40d3145b32f4f8b`:
  - Push: https://github.com/taxin404/arch-maintainer-skills/actions/runs/52493464936
  - Pull request: https://github.com/taxin404/arch-maintainer-skills/actions/runs/52493468003
- The real-package container build run [52492536529](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52492536529) successfully built/audited `bclone 1.76.2-1` on x86_64 and uploaded artifacts.
- That build was not a `devtools` clean-chroot build. aarch64/armv7h were not tested; the package was not installed or runtime-tested. Namcap reported non-fatal warnings.
- One OpenCode discovery/routing scenario was tested. Claude Code runtime loading and a broad behavior evaluation suite remain unverified.

## Outstanding review and safety

- An independent Arch packager/Package Maintainer review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo` has **not** been recorded.
- The owner explicitly requested PR #1 be merged before this review was obtained. That authorization does not count as an independent review and does not establish that privileged official-repository procedures are independently validated.
- Do not execute privileged official-repository transitions based only on this project's internal review.
- Do not publish to AUR/official Arch/custom repositories, alter package ownership, or perform destructive system operations without verified permissions and explicit authorization.

## Next exact actions

1. Inspect the follow-up branch diff and the current contents of all changed files.
2. Run repository validator, Python tests, shell syntax, and installer checks through GitHub Actions on the exact final PR head.
3. Confirm both push and pull-request CI pass.
4. Review PR #2 and verify both CI events on its exact latest head; do not merge without a fresh owner decision.
5. Obtain the independent Arch review before the privileged procedures are used operationally.
6. Later, add the bounded agent-behavior scenario suite described in `MAINTENANCE/BACKLOG.md`.
