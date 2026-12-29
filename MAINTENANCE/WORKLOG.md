## 2026-12-29 — Prepare promotion-ready launch surface

**Changes made on `promotion/launch-ready`:**
- Rewrote `README.md` as a concise landing page: hero, install CTA, 13-skill catalog, safety model, limits, and docs links. Detailed maintenance and contributor material stays in `CONTRIBUTING.md`, `AGENTS.md`, and `MAINTENANCE/`.
- Added `assets/readme/hero.svg`, `assets/readme/social-preview.svg`, and rendered `assets/social-preview.png` (1280x640).
- Added `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/CODEOWNERS`, `.github/dependabot.yml`, issue templates, PR template, and `.gitignore`.
- Pinned Actions to full commit SHAs in `.github/workflows/validate.yml` and added the pull-request-only `dco` job.
- Added the `v1.0.0` changelog entry and `MAINTENANCE/LAUNCH.md` with single post, thread, alt text, and post-merge release steps.
- Enabled GitHub Discussions, private vulnerability reporting, Dependabot alerts, and web-commit sign-off; added topics `makepkg`, `pacman`, `arch-linux`; created active `protect-main` ruleset (id `30783876`) requiring PRs and checks `validate` + `dco` (squash only, no "up to date" requirement, no bypass actors).

**Validation and evidence:**
- `python3 scripts/validate-skills.py`: validated 13 skills and repository-local links across 40 Markdown files.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 37 tests OK.
- `bash tests/test-installer.sh`: passed.
- `python3 audit_readme.py README.md`: local image and SVG basic checks passed.
- `hero.svg` rendered at 1200/900/360 px and `social-preview.png` at 1280x640; visually inspected for clipping and legibility.
- GitHub ruleset, settings, and topic updates confirmed through the GitHub API.
- PR [#4](https://github.com/taxin404/arch-maintainer-skills/pull/4) opened. Head `d127579` passed both CI events: [push 52500433485](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52500433485) and [pull request 52500471827](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52500471827), including `validate` and `dco`.
- Repository health audit (`repo-setup/audit.sh`) reports every item `ok`, including pinned Actions, PR-only main, required checks, vulnerability reporting, Discussions, Dependabot alerts, and web sign-off.
- Merge, tag, release, social-preview upload, and X post were not performed.

**Next actions:** Review and merge PR #4, then complete the owner post-merge steps in `MAINTENANCE/LAUNCH.md`.

## 2026-12-29 — Add recipe-level Namcap error gate and reconcile PR #2 handoff

**Changes made:**
- Confirmed PR #2 is merged into `main` as `e44ab75c0ce4eb80683850fa4212401e2ba3bcdd`.
- Removed stale draft/open PR #2 wording from STATUS.md and HANDOFF.md. Both files now record the merged baseline and explicitly leave PR lifecycle state to GitHub.
- Added an explicit check for `E:` findings from `namcap PKGBUILD`; warnings remain non-fatal.
- Added a separate regression test for recipe-level Namcap errors and warning-only output.
- Updated the remote-build guide and backlog to distinguish recipe-level and archive-level Namcap checks.

**Validation status:**
- The exact topic-branch head `23b14411c1cedeb79e2b4e1dd5dcf97f14566498` passed both repository CI events: [push 52497707727](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52497707727) and [pull request 52497771895](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52497771895). Both completed the full validation job successfully, including skill metadata/local links, Python tests, shell syntax, installer behavior, and Skills CLI file-placement checks for Claude Code and OpenCode.
- No package was built, installed, signed, or published by this documentation/template change.
- No AUR package or official/custom Arch repository was modified.
- The independent Arch packager/Package Maintainer review remains outstanding.

**Next actions:**
- Run repository CI against the exact topic-branch head and inspect the results.
- Review and merge the change only with the appropriate owner authorization.
- Continue with the bounded agent-behavior evaluation suite after this audit gap is closed.

---

## 2026-12-29 — Verify corrected remote-build template with a real package

**Validation and evidence:**
- Applied the corrected template to the separate `taxin404/bclone-remote-build-test` mirror; workflow run [52495209970](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970) completed successfully.
- The job passed source verification, Go compilation, package archive creation/inspection, Namcap audit, package/audit artifact upload, and build-log/environment artifact upload.
- Inspected the package/audit artifact [18132689262](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970/artifacts/18132689262): it contains `bclone-1.76.2-1-x86_64.pkg.tar.zst`, the archive contents listing, package metadata, Namcap output, and build environment.
- Inspected the logs artifact [18132664235](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970/artifacts/18132664235): it contains `build.log` and the environment record.
- Namcap reported four warnings (missing FULL RELRO, missing PIE, empty debug directory, and possibly unnecessary `glibc` dependency) and no `E:` findings. The new Namcap error gate therefore accepted the warning-only report.
- Makepkg emitted a warning about a `$srcdir` reference and printed a libfakeroot message, but finished creating the package archive. These warnings are retained for follow-up, not represented as clean output.
- This was a disposable `archlinux:base-devel` container build on x86_64, not a devtools clean-chroot build. aarch64/armv7h were not tested. The package was not installed or runtime-tested.
- The latest continuity-updated PR #2 head `c6d08a718d7fb93dace566af58019f0822a69fb0` passed both repository CI events: [push 52495665044](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495665044) and [PR 52495672378](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495672378).

**Next actions:**
- Keep PR #2 in draft until the owner reviews it and explicitly authorizes merging.
- Obtain the independent Arch packager/Package Maintainer review before any privileged official-repository procedure is used operationally.
- Add the bounded agent-behavior evaluation suite from BACKLOG.md as a separate follow-up.

---

## 2026-12-29 — Fix remote-build workflow template after post-merge review

**Changes made:**
- Confirmed PR #1 was merged into `main` as `3412de18cb43d9256a84cfa522b6a6c82b5e71be`.
- Corrected the invalid `${${ ... }}` GitHub Actions expressions in concurrency and artifact names.
- Removed path filters from push and pull-request triggers so changes to local sources and helper files such as `.service`, `.sh`, and `.desktop` files are not missed.
- Added explicit detection of Namcap `E:` findings. The audit output is still retained; warnings remain non-fatal.
- Added regression tests for valid GitHub expression syntax, all-change workflow triggers, and Namcap error detection.
- Updated STATUS and HANDOFF to reflect the actual merged state. Kept the independent Arch review explicitly open because no independent review was recorded before PR #1 merged.
- Added bounded agent-behavior evaluations to the backlog.

**Evidence and validation:**
- The post-merge review identified malformed GitHub expression syntax in all three locations: concurrency group, package artifact name, and log artifact name.
- Current follow-up branch: `fix/remote-build-template-and-status`; draft PR #2: https://github.com/taxin404/arch-maintainer-skills/pull/2.
- Both repository CI events passed on implementation/test commit `16dcd475cab6ba979bb29ebdc9d095ef566dc185`: [push 52495035807](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495035807) and [PR 52495040984](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495040984).
- The passing suite validated 13 skills/local links across 37 Markdown files, all 36 Python tests, shell syntax, installer behavior, and Skills CLI file-placement smoke tests for Claude Code/OpenCode.
- An earlier test attempt failed because the new Python regex assertion used a double-escaped whitespace token; this was corrected and the subsequent exact-head CI passed.
- A fresh real-package run of the corrected template is in progress in the bclone mirror: https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970. No result is claimed until its build, audit, and artifact-upload steps finish.
- The independent Arch packager/Package Maintainer review remains outstanding. The owner explicitly authorized PR #1 to merge before that review; this does not count as independent review completion.
- No AUR package or official/custom package repository was changed.

**Next actions:**
- Verify bclone mirror run 52495209970 and inspect its audit/artifacts if successful.
- Re-check PR #2 CI after the continuity-only update; do not merge without a fresh owner decision.
- Obtain the independent Arch review before privileged official-repository procedures are used operationally.
- Add the small agent-behavior evaluation suite from BACKLOG.md as a separate improvement.

---

## 2026-12-29 — Pass corrected real-package remote-build workflow

**Changes made:**
- Applied the corrected archive-audit invocation to the separate `taxin404/bclone-remote-build-test` mirror.
- Updated PR #1's validation section with the successful real-package run and its limits.

**Validation:**
- Git source retrieval and SHA-256 verification passed for `bclone 1.76.2-1`.
- Go compilation and package archive creation passed.
- Package archive inspection and metadata checks passed.
- Namcap archive audit passed using `namcap "$package"`; the tool reported non-fatal warnings.
- Package and audit/environment artifacts were uploaded successfully.
- Successful run: https://github.com/taxin404/bclone-remote-build-test/actions/runs/52492536529
- The run used a disposable Arch Linux container on x86_64. It was not a devtools clean-chroot build and did not test aarch64 or armv7h.
- No package was installed, runtime-tested, signed, or published.

**Remaining gates:**
- Obtain independent Arch packager/Package Maintainer review of privileged official-repository creation, promotion, and retirement procedures.
- Complete the owner's final review; PR #1 remains draft.

---

# Work log

Append new entries at the top. Keep previous entries intact. Each entry should distinguish changes made from checks actually run.

## 2026-12-29 — Fix remote-build regression test syntax

**Changes made:**
- Corrected a hyphen in a Python unittest method name to an underscore after the first CI run caught a syntax error.

**Validation:**
- The first push and pull-request CI runs both failed at the Python test-import stage; the skill metadata/link validator passed.
- The corrected test is queued for validation on the next exact feature-branch head.
- No package was built or published.


## 2026-12-29 — Add low-resource and remote build support

**Changes made:**
- Added guidance to separate package maintenance from local compilation, with resource inspection and no universal hardware cutoff.
- Added routes for a trusted remote Arch host and an optional GitHub Actions workflow using a disposable Arch Linux container.
- Added a copyable workflow template that checks PKGBUILD syntax, namcap findings, .SRCINFO consistency, source integrity, and package build output; it uploads logs and artifacts but never installs packages or publishes to AUR.
- Added artifact-evidence, privacy, untrusted pull-request, architecture, and publication boundaries.
- Documented that AUR itself does not run GitHub Actions and that a separate GitHub repository/mirror is required for that adapter.
- Documented that pkgctl build --offload to build.archlinux.org is intended for Arch Developers/Package Maintainers with staff access, not general AUR maintainers.
- Added standard-library regression tests for the remote workflow template.
- Narrowed the actual runtime skill test gate to OpenCode, the owner's active client.

**Validation:**
- This commit adds repository tests; push and pull-request CI results must be checked against the exact new head before calling them passed.
- No real package was built by this documentation/template change. End-to-end execution of the template against a real package repository remains a separate acceptance check.
- No package repository, AUR entry, GitHub release, or tag was modified.

**Next action:** Check exact-head CI, then run the template from a separate GitHub package mirror and inspect its build artifacts. Keep PR #1 draft until the external OpenCode and independent Arch-review gates are complete.


## 2026-12-29 — Verify GitHub About description and topics

**Changes made:**
- Owner confirmed the repository About metadata update.
- Verified the live GitHub repository API response. Description matches the approved full Arch package-maintenance scope.
- Confirmed the prior \`omarchy\` topic is no longer present. Current topics are \`agent-skills\`, \`ai-agents\`, \`arch-linux\`, \`archlinux\`, \`aur\`, \`package-maintenance\`, and \`pkgbuild\`.
- Marked the GitHub repository metadata task complete in BACKLOG.md.

**Validation:**
- Read-only GitHub repository API response confirmed the exact live description and topics.
- No repository code, default branch, PR state, or publication state was changed by the metadata update.
- Remaining external gates are actual skill discovery/invocation in real clients and independent review by an Arch packager/Package Maintainer.

**Next action:** Complete the real-client runtime checks and obtain the independent official-workflow review before promoting PR #1.


## 2026-12-29 — Pass final Skills CLI installation smoke test

**Changes made:**
- Fixed the CI smoke-test assertions to parse installed skill frontmatter by lines, avoiding fragile shell quoting.
- Kept the install test scoped to Claude Code and OpenCode with explicit \`--agent\` selections and \`--skill '*'\`; \`--all\` is intentionally not used because it targets every detected agent.
- Updated the backlog to distinguish successful CLI file-copy validation from actual client runtime loading.

**Validation:**
- Push run 52473209322 passed for commit \`b811288cb6389352ffdb7d56bdd0be43ee728e93\`.
- Pull-request run 52473216074 passed for the same commit.
- Both runs passed: skill metadata/local-link validation, Python regression tests, shell syntax, installer behavior, Node.js 22.20 setup, and Skills CLI installation/copy checks for Claude Code and OpenCode skill paths.
- The CLI smoke test proves that the CLI copies the expected files into both directory layouts and preserves frontmatter/references. It does not launch Claude Code or OpenCode or verify actual runtime discovery/invocation.
- A later continuity-only commit will trigger new runs; verify both workflows again against the exact live head before promotion.
- No Arch package, AUR entry, official/custom repository, tag, or GitHub release was changed.

**Next action:** Verify push and pull-request Actions on the exact branch head after the final continuity-file sync, then update PR #1's description with the final run IDs.

Append new entries at the top. Keep previous entries intact. Each entry should distinguish changes made from checks actually run.

## 2026-12-29 — Add Skills CLI installation smoke test

**Changes made:**
- Extended \`.github/workflows/validate.yml\` to install Node.js 22.20.0, matching the documented Skills CLI minimum.
- Added a CLI smoke test that targets Claude Code and OpenCode explicitly, copies all repository skills, and verifies the orchestrator and specialist frontmatter plus a bundled worked-example reference.
- Used \`--skill '*'\` with explicit \`--agent\` arguments. The CLI's \`--all\` mode targets every detected agent, so it is not appropriate for a test intended to exercise only two client directory layouts.
- Diagnosed an initial failed assertion: the CLI successfully copied all 13 skills, but the shell grep assertion was malformed by quoting. Replaced the grep check with a small Python frontmatter check. That fix is now on the branch.
- Updated BACKLOG.md to separate the completed CLI file-placement smoke test from the still-unverified actual client loading/invocation.

**Validation:**
- Existing repository checks (metadata/local links, Python tests, shell syntax, and installer behavior) passed in the first Skills CLI workflow run before the CLI smoke-test assertion failed.
- The CLI itself successfully installed all 13 skills to the Claude Code and shared agent skill directories during the first run.
- Workflow run for the revised assertion is pending; do not mark CI green until both push and pull-request runs pass on the same latest branch head.
- This test verifies CLI file installation/placement only. It does not launch Claude Code or OpenCode, verify their runtime skill-discovery behavior, or prove model compliance.
- No package was built, installed, or published; no AUR/official/custom repository, Git tag, or GitHub Release was changed.

**Next action:** Confirm final push and pull-request CI results for the exact branch head, then update the PR description and handoff with the observed outcomes.

Append new entries at the top. Keep previous entries intact. Each entry should distinguish changes made from checks actually run.

## 2026-12-29 — Complete internal content audit and add promotion-readiness materials

**Changes made:**
- Reviewed every repository skill and reference for routing consistency, command semantics, policy scope, safety gates, and local-link integrity.
- Fixed an additional Node.js packaging contradiction: the simple npm tarball install now uses \`--offline\`; dependency graphs must be staged and reviewed before package() rather than fetched implicitly during packaging.
- Added \`aur-pkgbuild/references/worked-examples.md\` with stable-source, VCS, prebuilt-binary, split-package, and service-package scenarios. Examples use reserved \`.invalid\` source hosts and explicit checksum placeholders so they cannot be mistaken for ready-to-run recipes.
- Added \`MAINTENANCE/MONITORING.md\` for a manual, evidence-backed review cadence. No automated monitor or scheduler is claimed.
- Added \`MAINTENANCE/RELEASE-CHECKLIST.md\` covering repository QA, CI, actual client loading, independent review, PR approval, tag/release, and post-release validation.
- Clarified in \`arch-repository-maintenance/SKILL.md\` that \`pkgctl repo create\` creates a GitLab packaging repository, needs GitLab API authentication, can clone with \`--clone\`, and does not itself approve a binary-repository promotion or confer maintainer permissions.
- Clarified Skills CLI installation behavior: \`--all\` targets all skills and all detected agents; \`-a/--agent\` targets selected clients; installation alone does not prove client loading.
- Documented the router/specialist boundary and the use of references for longer procedures in MAINTENANCE/DECISIONS.md.
- Reconciled MAINTENANCE/BACKLOG.md. Remaining gates are multi-client loading tests, an independent Arch packager review of privileged official transitions, the GitHub repository description/topics, and final CI on the exact release candidate.

**Primary sources checked:**
- https://wiki.archlinux.org/title/Arch_package_guidelines
- https://wiki.archlinux.org/title/AUR_submission_guidelines
- https://wiki.archlinux.org/title/Node.js_package_guidelines
- https://wiki.archlinux.org/title/Package_Maintainer_guidelines
- https://man.archlinux.org/man/PKGBUILD.5
- https://man.archlinux.org/man/pkgctl-repo-create.1
- https://man.archlinux.org/man/pkgctl-aur-drop-from-repo.1
- https://man.archlinux.org/man/pkgctl-license-check.1
- https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- https://agentskills.io/specification

**Validation and limitations:**
- GitHub Actions for the final commit of this work have not yet been checked; the exact branch head must be verified after the continuity-file updates.
- Local test commands were not run in this environment because a repository checkout is not mounted and direct shell network access is unavailable. GitHub Actions is the required execution path for the validator, Python tests, shell checks, and installer tests.
- The available shell does not have Node.js 22.20+ (it has 22.16) or installed AI clients, so actual install/load testing in two clients remains unverified.
- No independent human Arch packager/Package Maintainer was available to review the privileged official repository workflows. Current documentation was checked, but this is not a substitute for that second review.
- No Arch package was built, installed, runtime-tested, or published. No AUR, official Arch, custom repository, tag, or release was changed.

**Next action:** Verify both GitHub Actions runs on the exact final branch head; then keep the external client, independent-review, and GitHub-metadata gates visible for the project owner.
 

Append new entries at the top. Keep previous entries intact. Each entry should distinguish changes made from checks actually run.

## 2026-12-29 — Make official promotion and retirement role gates repository-specific

**Changes made:**
- Clarified that Package Maintainers maintain `extra` and Developers maintain `core`; the required role and actual GitLab project permission must match the package's source/target repository.
- Added the current documented `extra` promotion criteria: no official duplicate or competing promotion, popularity of at least 1% pkgstats or 10 AUR votes, named automatic exception classes, and the requirement for three other Package Maintainer approvals after an `aur-general` proposal for other exceptions.
- Clarified that popularity is an eligibility threshold, not a right to promotion; Package Maintainers are not obligated to promote a popular AUR package.
- Added the current recommendation to increment `pkgrel` by one when promoting an AUR package into `extra`.
- Tightened `pkgctl aur drop-from-repo` authorization: Package Maintainer for `extra`, Developer for `core`, plus explicit AUR write authority and actual GitLab project permissions.

**Primary sources checked:**
- https://wiki.archlinux.org/title/Package_Maintainers
- https://wiki.archlinux.org/title/Package_Maintainer_guidelines
- https://wiki.archlinux.org/title/Arch_User_Repository
- https://wiki.archlinux.org/title/Arch_terminology
- https://man.archlinux.org/man/pkgctl-aur-drop-from-repo.1

**Validation:**
- This is a documentation correction based on current Arch role/promotion policy and devtools documentation. CI has not yet run for these latest edits.
- No official repository, AUR package, or GitLab project was changed.

**Next action:** Verify CI on the final branch commit, then continue the remaining complete-content audit and multi-client validation.


## 2026-12-29 — Correct archive audit ordering around namcap and ldd

**Changes made:**
- Reordered `aur-quality/SKILL.md` so a built archive is listed and its metadata inspected before archive-level namcap dependency analysis.
- Added a specific warning that namcap's `depends` rule runs `ldd` on executables. Arch's ldd manual warns that unusual ELF interpreters can cause code execution.
- Added a safe initial-analysis option, `namcap -e depends`, for unknown archives; full dependency analysis must wait until static ELF review or run in a disposable isolated environment.
- Reworked the audit playbook to extract into a fresh temporary directory using bsdtar's default path protections, inspect file types and ELF program interpreters with readelf, and only then run archive-level namcap. Added direct namcap(1) and ldd(1) references and clarified that split-package archives must be inspected individually.
- Updated the AUR workflow router so it no longer implies running archive namcap before first-contact archive inspection.

**Primary sources checked:**
- https://man.archlinux.org/man/namcap/namcap.1
- https://man.archlinux.org/man/ldd.1
- https://wiki.archlinux.org/title/Creating_packages

**Validation:**
- Both GitHub Actions runs for commit `046af1aed2678366cfd855a70e8a250e173ef430` passed: push run 52469519733 and pull-request run 52469523420. They cover metadata/local-link validation, Python regression tests, shell syntax, and installer behavior.
- The archive review commands use one explicit package archive at a time; repeat the first-contact review for every archive in a split package.
- No package archive was executed or installed as part of this documentation audit.

**Next action:** Verify repository CI for the final branch commit and continue the remaining consistency audit.


## 2026-12-29 — Finish small pacman and AUR SSH usability corrections

**Changes made:**
- Added the `paccache(8)` manual to the pacman skill's primary references; it documents dry-run and removal operations and identifies the manual as part of pacman-contrib.
- Added `install -d -m 700 ~/.ssh` before the dedicated AUR SSH key generation example in both the AUR maintenance skill and its lifecycle reference. This creates the SSH directory when missing and sets restrictive directory permissions.
- Rechecked the AUR request rules: orphan requests generally follow two weeks without maintainer response after an out-of-date flag and have a two-week cooldown; flags older than 180 days are the documented automatic-accept exception. Deleted package Git repositories remain cloneable.

**Primary sources checked:**
- https://man.archlinux.org/man/paccache.8
- https://wiki.archlinux.org/title/AUR_submission_guidelines

**Validation:**
- Documentation-only changes; final branch CI must be checked before marking validation complete.
- No package build, key generation, AUR push, or system mutation was performed.

**Next action:** Verify CI for the final branch commit and continue the remaining orchestration/reference consistency audit.


## 2026-12-29 — Audit AUR, pacman, helper, VCS, and build guidance

**Changes made:**
- README.md now lists both `base-devel` and `devtools`: `base-devel` is the standard `makepkg` build prerequisite; `devtools` adds `pkgctl` and clean-chroot tooling.
- arch-pacman/SKILL.md now explains that `paccache` comes from `pacman-contrib`, gives a full-upgrade-safe install command if it is missing, and states that `paccache -d` is a dry run before any removal.
- aur-build/SKILL.md now accurately documents `makepkg --nobuild` (it runs `prepare()`), `--clean` (removes leftover work files after a successful build), and `--printsrcinfo` (generates .SRCINFO). Removed a duplicate `makepkg --syncdeps` example.
- Corrected a factual error in aur-build/SKILL.md: current `makepkg(8)` does provide `--noprepare`; it skips `prepare()`. The previous guidance incorrectly said not to expect that option.
- aur-vcs/SKILL.md now explicitly warns that `makepkg --nobuild` executes `prepare()`, so it must not be treated as a passive inspection command.
- Reviewed AUR lifecycle/request rules, AUR source-license policy, pacman partial-upgrade/removal behavior, helper review capabilities, Aura 4 privilege handling and AUR commands, native VCS handlers/selectors, source integrity, makepkg stage semantics, archive audit steps, and clean-chroot dependency injection.

**Primary sources checked:**
- https://wiki.archlinux.org/title/AUR_submission_guidelines
- https://wiki.archlinux.org/title/AUR_helpers
- https://wiki.archlinux.org/title/VCS_package_guidelines
- https://wiki.archlinux.org/title/Makepkg
- https://wiki.archlinux.org/title/Creating_packages
- https://man.archlinux.org/man/PKGBUILD.5
- https://man.archlinux.org/man/makepkg.8
- https://man.archlinux.org/man/pacman.8
- https://man.archlinux.org/man/paccache.8
- https://man.archlinux.org/man/pkgctl-build.1
- https://fosskers.github.io/aura/aur.html
- https://fosskers.github.io/aura/migration.html

**Validation:**
- Documentation was compared with the current primary sources above; the repository CI has not yet run against these edits.
- No PKGBUILD was built, installed, or published as part of this documentation audit.

**Remaining audit scope:**
- The complete all-files audit remains open. Continue with aur-workflow/ArchWiki coverage, arch-maintainer orchestration and repository-safety routing, plus consistency checks across references.
- Independent review of privileged official-repository creation/promotion/retirement workflows remains open.

**Next action:** Run repository CI for the final commit, then continue the remaining orchestrator and coverage-map review.


## 2026-12-29 — Move devtools prerequisite to the top of the README

**Changes made:**
- Moved the Arch `devtools` installation command directly below the README's project scope so package-building prerequisites are visible before the skill catalog and installation instructions.
- Kept the scope precise: `devtools` is needed for the documented `pkgctl`/clean-chroot workflows, not for installing or reading skills or for simpler direct `makepkg` builds.
- Kept the full-upgrade-safe command: `sudo pacman -Syu devtools`.

**Validation:**
- The previous documentation commit `ed25f7436861a59f335a9854d23ccf0ad5bf0e0d` passed both push and pull-request GitHub Actions runs.
- The updated README and continuity files require fresh Actions runs on the final commit; do not claim those checks passed until confirmed.
- No package was built, installed, or published.

**Next action:** Verify both CI runs for the final documentation commit.


## 2026-12-29 — Document the devtools build prerequisite

**Changes made:**
- Added an Arch Linux build-tools section to README.md with the installation command `sudo pacman -Syu devtools`.
- Clarified that `devtools` provides `pkgctl` and clean-chroot build utilities, and is optional for installing/reading the skills or doing simpler direct `makepkg` workflows.

**Sources checked:**
- Current `devtools(7)` documentation describes the package as the Arch Linux developer toolset and lists `pkgctl` and clean-chroot tools.
- Current `pkgctl(1)` documentation identifies `pkgctl` as the unified frontend for devtools.

**Validation:**
- Existing parent commit `40e7ac4a6ea863519e3986f273ae34bab7e6900b` passed GitHub Actions runs 52466335119 (push) and 52466337353 (pull request).
- Both GitHub Actions runs for commit `9c53f1f3bad503fa8ec0d21b257fc9c96cf8c901` subsequently completed successfully: push run 52467299098 and pull-request run 52467294152. The workflow covers metadata/local-link validation, Python tests, shell syntax, and installer behavior.
- No package was built, installed, or published.

**Next action:** Verify CI for the final documentation commit, then continue the open content/security audit.


## 2026-12-29 — Verify current baseline and synchronize PR/handoff

**Changes made:**
- Confirmed the current feature branch head and refreshed the draft PR title/body to include full Arch coverage, provider-neutral continuity, specialist package guidance, VCS handler correctness, and privileged official repository transitions.
- Verified public-facing README/CONTRIBUTING/CHANGELOG/AGENTS files no longer refer to the previous repository URL. AUR-specific use of the term remains only where it accurately describes AUR-scoped skills.
- Rechecked GitHub branch, PR and CI state.

**Validation:**
- GitHub Actions for commit 3a23c0db5f201727caf4ffc9595645633ee94f3b completed successfully.
- The workflow passed metadata/local-link validation, Python regression tests, shell syntax checks, and installer behavior tests.
- PR #1 remains open as a draft, points at the validated feature branch, and has not been merged.
- No real Arch package was built, installed, runtime-tested, or published.

**Outstanding work:**
- Complete the line-by-line factual/security audit of every skill and reference.
- Independently review the official repository creation/promotion/retirement instructions before any real use.
- Test skill discovery/loading in at least two compatible AI clients.
- Update GitHub repository description/topics manually; current description remains AUR-focused.

**Next action:** Continue the full skill content audit, then test installation and skill discovery in another compatible AI client.

## 2026-12-29 — Clarify official promotion roles and finish build example edge cases

**Changes made:**
- Clarified the official Arch role split: Developers maintain core, Package Maintainers maintain extra and oversee AUR operations; the exact target GitLab project permission still must be verified.
- Distinguished creating an official package's Git repository with pkgctl repo create from requesting a new general-purpose project in the Arch GitLab namespace, which follows a separate infrastructure request process.
- Added the AUR-to-official promotion gate: official acceptance is a maintainer decision, not automatic after a successful build or a vote threshold. Require no official duplicate, packaging policy/license compliance, an authorized staff role, and target project permission.
- Updated the Node.js unscoped npm tarball example to define its upstream npm package variable and alias the source filename consistently, then keep npm's cache under $srcdir with --cache.
- Fixed the Git VCS source selector example so branch, tag, and commit are mutually exclusive and pinned tag/commit examples prefer deterministic-export checksums where supported.
- Re-checked current Arch documentation for PKGBUILD VCS handling, Meson, Node.js, Go, Rust, Package Maintainer roles, and staff services.

**Validation:**
- GitHub Actions run 52466056300 for commit dadb2d05b8430561947ed955ece9829c89bcf9a6 completed successfully. Skill metadata/local links, Python tests, shell syntax and installer behavior all passed.
- Earlier runs for b99d8be and a815664 also passed, covering Node.js cache isolation and mutually exclusive VCS selector examples.
- No real package was built, installed, runtime-tested, or published.

**Remaining work:**
- Full line-by-line audit of all skills and references remains open.
- Multi-client discovery/loading tests remain open.
- GitHub repository description/topics still require manual Settings changes.
- Official package creation/retirement commands need independent permission/side-effect review before any real execution.

**Next action:** Continue the content/security audit and test skill discovery/loading with a second compatible client.

## 2026-12-29 — Fix VCS selector examples and Node.js cache isolation

**Changes made:**
- Rewrote the Git VCS selector block so branch, tag, and commit are explicitly mutually exclusive alternatives. A pasted example no longer reassigns source three times and silently leaves only the last selector active.
- Removed makepkg --syncdeps from the VCS verification example because it can install host dependencies; the instructions point to the approval-gated build workflow or clean chroot instead.
- Made the npm registry-tarball example self-contained for an unscoped package: _npmname is defined, the source filename is aliased consistently, noextract and package() use that same filename, and the checksum must match the exact tarball.
- Added --cache "$srcdir/npm-cache" to the npm install example and explained that the command can still fetch transitive dependencies. This prevents writing npm cache data into the maintainer's home directory.

**Sources checked:**
- Current PKGBUILD(5) lists Bazaar, Git, Subversion, Fossil and Mercurial as native makepkg VCS handlers; other VCS require manual checkout in prepare().
- Current Meson package guideline documents the source/build positional arguments and the arch-meson wrapper.
- Current Node.js package guideline documents _pkgname, versioned registry tarballs, noextract, npm install -g --prefix, and the temporary npm cache guidance.
- Current Go package guideline documents the GOPATH/CFLAGS/GOFLAGS handling and notes that Makefiles often override GOFLAGS.
- Current Rust package guideline documents cargo fetch --locked --target host-tuple and respecting upstream rust-toolchain files.

**Validation:**
- Both GitHub Actions runs for commit a815664d84ee4ab6938bb01dc9c921349dd3bd23 completed successfully.
- The newest Node.js example commit b99d8be054000986b7073dc7a5cc69be14208888 had two Actions runs queued at the time this entry was written.
- No actual package was built, installed, runtime-tested, or published.

**Remaining work:**
- The complete line-by-line security/factual audit is still open.
- Cross-agent skills loading has not been demonstrated in two separate AI clients.
- The repository description/topics still need a manual Settings update.

**Next action:** Verify CI for the newest branch head, then continue the full audit and add worked package-maintenance scenarios.

## 2026-12-29 — Harden package archive review and system-change gates

**Changes made:**
- Updated aur-quality/references/audit-playbook.md to state the libarchive extraction protections relied on by the audit: inspect archive listing first, extract as an unprivileged user into a fresh temporary directory, use bsdtar -xkf, keep default absolute-path/.. /symlink checks enabled, and never use -P or -U for untrusted package archives.
- Removed a duplicate/misleading pacman example that was labelled as a reinstall but repeated the normal full-upgrade install command.
- Updated aur-build/SKILL.md to make clear that makepkg --syncdeps can invoke pacman to install missing dependencies on the host and requires user approval before an agent triggers that system change.
- Updated aur-quality/SKILL.md to require approval before installing ShellCheck or namcap when they are not already available.
- Confirmed the installer tests check that default install preserves an unrelated symlink, while explicit --update retargets it; README and installer help warn that opt-in behavior can overwrite any conflicting symlink at a skill name.
- Added a manual backlog item for the GitHub repository description/topics, because the available GitHub integration exposes repository metadata reads but no repository-settings update operation.

**Sources checked:**
- Current Arch pkgctl-build(1) confirms -I/--install-to-chroot FILE and -i/--install-to-host MODE; --install-to-host modes are all and auto.
- Current makepkg(8) documents --printsrcinfo; instructions treat it as PKGBUILD evaluation and require prior review.
- Current Arch bsdtar(1) documents default protections against absolute paths, .. components, and symlink traversal, and warns that -P disables those protections.
- Current ArchWiki partial-upgrade guidance reiterates that package database refresh must be paired with a full system upgrade.

**Validation:**
- Both GitHub Actions runs for commit 155842a207402b7f84e2c23b8288ee94e456974d completed successfully.
- The later documentation changes produced a new current head; check the exact current SHA before claiming final green status. At the time this entry was written, the latest head was 6ecd6f418d1382ed36666c7af26caa8913ac3857 with Actions still running.
- No real package was built, installed, runtime-tested, or published.

**Remaining work:**
- The repository description/topics remain stale and require a manual GitHub Settings edit.
- The complete line-by-line audit and multi-client skill discovery testing remain open.

**Next action:** Verify CI for the newest commit, then continue the full skill audit and test compatibility in a second skills-aware client.

## 2026-12-29 — Expand Markdown link validation and regression coverage

**Changes made:**
- Replaced the simple inline-link regex with a small destination scanner supporting inline links/images, balanced parentheses in local paths, and angle-bracket destinations containing spaces.
- Added validation of reference-style Markdown link definitions such as [guide]: references/guide.md.
- Preserved URL fragment parsing while validating the underlying local file path. Heading IDs themselves are not validated because slug generation and explicit-anchor behavior vary between Markdown renderers.
- The validator continues to ignore fenced code examples, reject path escapes after resolving symlinks, and report missing local files.
- Added tests for valid/broken reference definitions, nested parentheses, angle-bracket paths with spaces, fragments, and symlink escapes.

**Validation:**
- Both GitHub Actions runs for commit 26ea9d8dd8913b5f128435c5e106c26bbb93dcc8 completed successfully.
- The workflow confirmed metadata and local-link validation, all Python regression tests, shell syntax checks, and installer behavior.
- The parser remains a deliberately constrained YAML subset and the link scanner is not a complete CommonMark parser.

**Remaining limitations:**
- Renderer-specific heading IDs are not verified.
- Some less common Markdown forms such as link references with unusual multiline formatting, complex title syntax, HTML-generated links, and autolinks are outside the checker’s scope. Those still require a compatible Markdown-aware lint tool or manual review.

**Next action:** Add malformed-frontmatter regression tests, then continue the content/security audit of the remaining skills and references.

## 2026-12-29 — Add specialist packaging decision guide and tighten edge cases

**Changes made:**
- Added aur-pkgbuild/references/specialized-packages.md covering Electron, modern .NET versus Mono/CLR, DKMS, precompiled kernel modules, fonts, web applications, proprietary/non-free applications, and security-sensitive packages.
- Linked the guide from aur-pkgbuild and aur-package-standards, and from the build-system reference.
- Corrected DKMS architecture guidance: a source-only DKMS package is normally arch=('any'); architecture-specific prebuilt helper payloads must be classified separately.
- Corrected non-free naming guidance: general AUR prebuilt alternatives commonly use -bin when upstream source is available, but the Arch nonfree guideline says not to use -bin when the proprietary source is unavailable.
- Updated aur-source-research and aur-maintenance to keep the non-free naming exception visible at package-model selection and AUR submission time.
- Fixed the Meson example to use source-first arch-meson arguments and the Meson --destdir install option; simplified the Go example caveats.
- Updated status, backlog, and handoff records for the expanded specialist coverage.

**Primary sources checked:**
- https://wiki.archlinux.org/title/Electron_package_guidelines
- https://wiki.archlinux.org/title/CLR_package_guidelines
- https://wiki.archlinux.org/title/DKMS_package_guidelines
- https://wiki.archlinux.org/title/Kernel_module_package_guidelines
- https://wiki.archlinux.org/title/Font_packaging_guidelines
- https://wiki.archlinux.org/title/Web_application_package_guidelines
- https://wiki.archlinux.org/title/Nonfree_applications_package_guidelines
- https://wiki.archlinux.org/title/Security_package_guidelines
- https://wiki.archlinux.org/title/Arch_package_guidelines
- https://learn.microsoft.com/en-us/dotnet/core/deploying/

**Validation:**
- Both GitHub Actions runs for commit 46b62961f70bb3f55a2cb256c662d0d120aad8b1 completed successfully.
- The specialized guide itself passed both repository workflow runs at commit c62473010eb0803b8009f60481f31ca336054ad0.
- Subsequent link, DKMS/non-free edge-case, and continuity updates have their own runs; verify the latest branch head before claiming green CI.
- No real package was built, installed, runtime-tested, or published.

**Remaining work:**
- The validator still checks only a limited subset of Markdown inline links; reference-style links, anchors, and nested parentheses need test coverage or an explicit documented limitation.
- The full line-by-line audit of all remaining skills/references is still open.
- Multi-client skills discovery and loading has not been tested.

**Next action:** Check current CI, then improve Markdown link validation and complete the remaining safety/content audit.

## 2026-12-29 — Audit build-system recipes and official repository workflows

**Scope reviewed:**
- Build-system examples in aur-pkgbuild/references/build-systems.md: CMake, Meson, PEP 517 Python, Go modules, Rust/Cargo, Node.js/npm, and Java.
- Official Arch packaging repository workflows in arch-repository-maintenance/SKILL.md.
- Custom pacman repository database/signing workflow in the same skill.

**Changes made:**
- CMake: added the CTest registration caveat and concrete guidance for staging FetchContent inputs and preventing undeclared configure/build downloads.
- Meson: clarified source/build directory order, used the canonical source-first arch-meson form, added the controlled subproject download step, and used the documented DESTDIR install option.
- Go: added optional module test handling and a package staging example; clarified that the command path and produced executable must match upstream.
- Rust: made the stable toolchain conditional so upstream toolchain files are respected; derived the Cargo fetch target from the active rustc; documented Cargo.lock requirements, cross-compilation, offline fetch/build behavior, tests, and a single-binary packaging example.
- Node.js: documented the official npm tarball/noextract pattern, isolated npm cache guidance, and the caveat that npm may fetch transitive dependencies or execute lifecycle scripts.
- Python and Java guidance were checked against the current Arch specialist pages; existing PEP 517 and Java filesystem guidance retained with clarifications.
- Official repository workflow: corrected clone/configure behavior, documented pkgctl version setup/check/upgrade and .nvchecker.toml requirements, clarified the --install-to-host MODE argument, and made the --db-update release behavior explicit.
- Custom repository workflow: distinguished signing package archives from signing the database and documented repo-add sidecar signature embedding/verification behavior.

**Primary sources checked:**
- https://wiki.archlinux.org/title/CMake_package_guidelines
- https://wiki.archlinux.org/title/Meson_package_guidelines
- https://wiki.archlinux.org/title/Python_package_guidelines
- https://wiki.archlinux.org/title/Go_package_guidelines
- https://wiki.archlinux.org/title/Rust_package_guidelines
- https://wiki.archlinux.org/title/Node.js_package_guidelines
- https://wiki.archlinux.org/title/Java_Package_Guidelines
- https://man.archlinux.org/man/pkgctl-repo-clone.1
- https://man.archlinux.org/man/pkgctl-repo-configure.1
- https://man.archlinux.org/man/pkgctl-build.1
- https://man.archlinux.org/man/pkgctl-release.1
- https://man.archlinux.org/man/pkgctl-version.1
- https://man.archlinux.org/man/pkgctl-version-check.1
- https://man.archlinux.org/man/pkgctl-version-setup.1
- https://man.archlinux.org/man/pkgctl-version-upgrade.1
- https://man.archlinux.org/man/makepkg.8
- https://man.archlinux.org/man/repo-add.8

**Validation:**
- GitHub Actions for commits 87a10f7a14984382157b77116bedb91f97273868, a6003612089afb2c51f5eeeaa887828f63230b44, and f0b7def85bf204077c8cc3c48d86d48c8189cfd9 completed successfully.
- The official repository skill update at 6c4f28c81254461b99a8527a731307f7c0ebac86 also had both workflow runs complete successfully.
- The latest Go package example and subsequent continuity updates have their own latest-commit Actions run pending at the time this entry was written.
- No actual PKGBUILD was built, installed, runtime-tested, or published in this documentation audit.

**Remaining work:**
- Audit the remaining skills and reference files for stale policy, unsafe examples, incorrect commands, and contradictions.
- Check the remaining specialized package topics, especially Electron, .NET, DKMS, kernel modules, web applications, fonts, and proprietary software.
- Verify skill discovery/install behavior in more than one compatible agent/client.

**Next action:** Confirm CI for the exact current branch head, then continue with the remaining specialist topics and the AUR/pacman/quality/maintenance skill audits.

## 2026-12-29 — Harden Agent Skills metadata validation

**Changes made:**
- Updated scripts/validate-skills.py to reject plain YAML null, boolean, and numeric scalars where Agent Skills requires strings.
- Enforced string-valued entries inside the optional metadata mapping.
- Made metadata: {} the explicit representation for an empty map; bare metadata: is no longer silently treated as an empty mapping.
- Added regression tests for integer/float metadata values, null values, quoted numeric strings, and explicit/implicit empty mappings.

**Validation and evidence:**
- Two intermediate commits failed the validator test job because the newly added test fixtures contained escaped newline text instead of actual YAML line breaks. The fixture strings were corrected; this is recorded rather than hidden.
- Both GitHub Actions runs for commit 0d51f6831aa1fcf4b0e0f269de8d76282ca277ea completed successfully.
- In those runs, skill metadata/local-link validation, Python tests, shell syntax checks, and installer behavior all passed.
- The metadata parser remains a deliberately constrained YAML subset, not a complete YAML implementation. It rejects unsupported syntax rather than claiming full YAML compatibility.
- No actual Arch package was built, installed, runtime-tested, or published.

**Next action:** Continue the P0 audit of all skill/reference instructions, starting with language-specific build recipes and safety-sensitive packaging operations.

## 2026-12-29 — Add copy-paste bootstrap for switching AI providers

**Changes made:**
- Added MAINTENANCE/NEW-AGENT-PROMPT.md, a provider-neutral prompt that tells a new agent what to read, how to verify the live branch/PR/CI, which backlog task to continue, and how to record its work.
- Linked the bootstrap prompt from README.md and the repository agent instructions.
- Recorded the provider-switch decision and updated project status/backlog.

**Validation:**
- The prompt is plain Markdown and does not depend on any AI provider or proprietary memory feature.
- Changes at this point still require CI for their final branch head.
- No real package build or publication was performed.

**Next action:** Verify CI for the latest commit and continue the unfinished technical audit.

## 2026-12-29 — Fix handoff portability and clarify skill routing

**Changes made:**
- Moved the package maintenance record into arch-maintainer/references/ so the template is installed with the main skill instead of being stranded in the repository root.
- Updated all live documentation and continuity links to the bundled template path.
- Scoped aur-workflow explicitly to AUR and local PKGBUILD workflows; arch-maintainer is now the broad all-repository entry point.
- Corrected the Rust packaging example so cargo fetch derives the actual build host target triple rather than leaving host-tuple as a copyable placeholder.
- Added a durable decision explaining why skill-required resources belong inside the owning skill directory.

**Validation and evidence:**
- An intermediate commit failed the local-link validator while the template was being moved and references were being updated in separate commits. The failure was transient and the next completed branch revision fixed the references.
- Both GitHub Actions runs for commit aa5ea17b794dcae5a372e5fbc51f7151dce6a211 completed successfully. All four validation steps succeeded: metadata/local links, Python tests, shell syntax, and installer behavior.
- Current branch changes after aa5ea17 still require their own Actions result before being called green.
- Consulted current Arch Rust and Python package guidelines. The Rust target tuple placeholder was clarified; the example remains conditional and must be adapted for cross-compilation or upstream-specific toolchains.
- No actual package was built or published.

**Next action:** Verify CI for the newest commit, then continue the broad factual/security audit of the existing skill instructions.

## 2026-12-29 — Expand scope and add cross-agent continuity

**Goal:** Make the project a complete, provider-neutral Arch package-maintenance toolkit that a different AI agent can continue working on.

**Repository state checked:**
- Repository successfully renamed to taxin404/arch-maintainer-skills.
- Development branch: feat/aur-skills-v2-overhaul.
- Pull request #1 remained open and in draft state at the time checked.
- No changes made to main.

**Changes made:**
- Added arch-maintainer/SKILL.md as the full-lifecycle coordinator.
- Added arch-repository-maintenance/SKILL.md for official Arch packaging repositories and custom pacman repositories.
- Added AGENTS.md with provider-neutral working and continuity rules.
- Added MAINTENANCE/STATUS.md, DECISIONS.md, and this append-only WORKLOG.md.

**Validation and evidence:**
- Verified the renamed repository and branch pull request through GitHub.
- Verified that the Agent Skills format permits portable skill directories with SKILL.md, references, scripts, and assets.
- Consulted current Arch devtools/pkgctl man pages for repository cloning, clean-chroot builds, version checking, and release behavior.
- The new skill content has not yet completed the repository validator/CI run at the time of this entry.
- No real PKGBUILD was built, installed, or runtime-tested as part of this documentation work.

**Remaining work:**
- Add MAINTENANCE/HANDOFF.md and MAINTENANCE/BACKLOG.md.
- Add a package-level maintenance record template.
- Update README, CONTRIBUTING, and CHANGELOG for the new repository name and project scope.
- Re-run validator, tests, installer tests, and current-branch CI.
- Continue factual review of every skill and reference.

**Next concrete action:** Finish the continuity files and package maintenance template, then update the public-facing project documentation.


## 2026-12-29 — Fix remote Arch build template after real-package run

**Changes made on `feat/aur-skills-v2-overhaul`:**
- Forwarded the embedded build script to Docker with `docker run --rm -i`; without `-i`, the container could exit without executing the stdin script.
- Added Git to the Arch container's package installation and environment record so makepkg can retrieve Git VCS sources.
- Replaced the unsupported `namcap -e depends` invocation with `namcap "$package"`, using the installed Namcap version's configured default archive rules.
- Expanded `tests/test_remote_build.py` to assert stdin forwarding, Git installation/version recording, and the supported archive-audit command.
- Updated the remote-build guide to avoid assuming that a legacy Namcap rule name is available in every version.

**Validation evidence:**
- The separate bclone mirror run 52488567547 retrieved the Git source and passed the declared SHA-256 validation.
- The same run completed Go compilation, package(), makepkg archive creation, and produced `bclone 1.76.2-1`.
- The run failed only after packaging, when Namcap 3.6.0 rejected `-e depends` with `Rule 'depends' does not exist`. Because the audit step failed, the success-only archive artifact was not uploaded or inspected.
- Push run 52490214238 and PR run 52490219629 both passed for feature head `a2124566e1a1a069acfee6bd1f94f42e5f370811`, including the updated remote-build regression tests.

**Remaining gates:**
- Apply the corrected PR template to the separate bclone mirror, run it again, and inspect the uploaded package, audit, and environment artifacts.
- Obtain the independent Arch packager/Package Maintainer review of privileged official repository workflows. Internal review and CI are not substitutes for that external review.
- PR #1 remains a draft; `main` has not been changed, and no release or package publication has occurred.
