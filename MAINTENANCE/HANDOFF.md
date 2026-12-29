# Next-agent handoff

Last updated: 2026-12-29

## Project

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Active branch: feat/aur-skills-v2-overhaul
- Pull request: https://github.com/taxin404/arch-maintainer-skills/pull/1
- PR #1 is open as a draft and is not merged.
- \`main\` has not been modified by this work.
- Work on the feature branch only. Do not merge, tag, release, or publish without the repository owner's explicit approval.

## Objective and architecture

This is a provider-neutral Agent Skills toolkit for end-to-end Arch Linux package maintenance: local PKGBUILDs, AUR, official Arch packaging Git repositories, and custom pacman binary repositories.

- \`arch-maintainer/SKILL.md\` is the sole full-lifecycle orchestrator.
- \`arch-repository-maintenance/SKILL.md\` covers official Arch and custom binary repositories.
- \`aur-workflow/SKILL.md\` is a subordinate AUR/local-PKGBUILD router.
- Specialist skills own focused procedures; longer detail belongs in each skill's \`references/\` directory.
- \`MAINTENANCE/\` is the durable project continuity record, not chat memory.

## Work completed

- Reviewed all skill and reference documents for unsafe guidance, command semantics, routing, policy scope, and contradictions.
- Added worked examples for stable source, VCS, prebuilt binary, split, and service packages. These remain illustrative and not directly buildable.
- Added a manual maintenance-monitoring cadence and a collection release/promotion-readiness checklist.
- Tightened npm packaging to avoid implicit network access during the package stage.
- Clarified `pkgctl repo create` authentication, Git repository creation effects, and its distinction from official binary-repository promotion/approval.
- Updated Skills CLI documentation for Node.js >=22.20, `--all`, selected-agent targeting, and the distinction between installation and actual client loading.
- Added a GitHub Actions CLI smoke test targeting Claude Code and OpenCode output directories. It checks skill frontmatter and a bundled reference.
- Added low-resource build selection and a remote-build guide under aur-build/references/.
- Added an optional GitHub Actions workflow template under aur-build/templates/. It builds inside a disposable Arch Linux container, uploads artifacts/logs, and contains no AUR publishing credentials or publication steps.
- Added regression tests for read-only permissions, untrusted pull-request trigger safety, no secrets/publishing, Arch container usage, build commands, and artifact handling.
- Clarified that an AUR-only Git remote cannot execute GitHub Actions without a separate GitHub mirror; container builds are not devtools clean-chroot builds.

- Reviewed all skill and reference documents for unsafe guidance, command semantics, routing, policy scope, and contradictions.
- Added worked examples for stable source, VCS, prebuilt binary, split, and service packages. These remain clearly illustrative and not directly buildable.
- Added a manual maintenance monitoring cadence and a collection release/promotion-readiness checklist.
- Tightened npm packaging to avoid implicit network access during the package stage.
- Clarified \`pkgctl repo create\` authentication, Git repository creation effects, and its distinction from official binary-repository promotion/approval.
- Updated Skills CLI documentation for Node.js >=22.20, \`--all\`, selected-agent targeting, and the distinction between installation and actual client loading.
- Added a GitHub Actions CLI smoke test targeting Claude Code and OpenCode output directories. It checks skill frontmatter and a bundled reference.
- Reconciled README, CHANGELOG, DECISIONS, BACKLOG, WORKLOG, STATUS, and HANDOFF.
- CI test diagnosis: the first smoke-test attempt copied all 13 skills successfully but failed because its shell grep assertion was malformed. It was replaced with Python frontmatter assertions. The corrected version is committed; see the live CI runs before relying on it.

## Latest known repository state

- Feature branch: `feat/aur-skills-v2-overhaul`.
- Latest confirmed feature head: `d7e5b34b5b188d7559728c14a11a9e2e445497fd`.
- PR #1 is open, draft, and unmerged; `main` remains untouched.
- The PR description was updated after the successful bclone mirror run to record the evidence and limitations.

## Latest validation and remaining gates

- Push run 52490547330 and pull-request run 52490553463 both passed on feature head `d7e5b34b5b188d7559728c14a11a9e2e445497fd`.
- OpenCode runtime discovery was exercised: `arch-maintainer` loaded from `.agents/skills/` and routed a planning-only AUR review to the expected specialists.
- Corrected real-package mirror run [52492536529](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52492536529) passed source retrieval/checksum verification, compilation, package creation, archive inspection, Namcap audit, and artifact upload for `bclone 1.76.2-1`.
- The real-package test used a disposable Arch Linux container on x86_64. It was not a devtools clean-chroot build; aarch64 and armv7h were not tested. Namcap reported non-fatal warnings.
- No independent Arch packager/Package Maintainer review has been recorded.

## Remaining external gates

1. **Independent Arch reviewer:** obtain an independent review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo`, including roles, permissions, public side effects, disown semantics, and force-push risk.
2. **Owner review:** complete the final review and explicitly authorize any merge.

## Validation limits

- Repository CI validates metadata/local links, Python tests, shell syntax, installer behavior, and Skills CLI file placement. It does not itself build Arch packages.
- The separate mirror test was a disposable Arch container build, not a devtools clean-chroot build.
- The bclone package was built and audited but was not installed or runtime-tested.
- OpenCode behavior was tested only for the recorded discovery/routing scenario; Claude Code runtime loading remains unverified.
- The validator intentionally supports a constrained YAML/Markdown subset, not the full YAML or CommonMark specifications.
- No automated monitoring is configured.

## Next exact actions

1. Obtain the independent Arch packager/Package Maintainer review.
2. Complete owner review; keep PR #1 draft until both gates are satisfied.
3. Re-check exact-head CI before any merge decision.

## Safety

Never merge PR #1, change \`main\`, publish to AUR/official Arch/custom repositories, change package ownership, create a tag/release, or perform privileged official package transitions without explicit approval and verified permissions. Never store credentials, private keys, passwords, tokens, or signing keys in repository files.
