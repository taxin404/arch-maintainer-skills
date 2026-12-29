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

The continuity updates and workflow test fix advance the branch. Always query the live branch head before relying on the values below:
- Last confirmed feature head before the latest continuity updates: \`0ff719e90787bf717ffbef48844017d7c8ed8222\`.
- PR #1 must point to the latest feature SHA, remain open/draft, and remain unmerged.
- Both push and pull-request Actions must complete successfully for the exact same current head.
- The workflow checks skill metadata/local links, Python tests, shell syntax, installer behavior, and Skills CLI copied-file smoke tests for Claude Code/OpenCode paths.

## Latest validation and remaining gates

- Current feature head: `a2124566e1a1a069acfee6bd1f94f42e5f370811`.
- Push run 52490214238 and pull-request run 52490219629 both passed on that exact SHA.
- OpenCode runtime discovery was exercised: `arch-maintainer` loaded from `.agents/skills/` and routed a planning-only AUR review to the expected specialists.
- The separate bclone mirror run 52488567547 passed source retrieval/checksum verification, compilation, and package creation for `bclone 1.76.2-1`, but failed at the old `namcap -e depends` command before archive-artifact upload.
- The PR template now includes Docker stdin forwarding, installs Git, and uses `namcap "$package"`. The regression tests passed on the current feature head. The corrected template still needs a fresh real-package mirror run and artifact inspection.

## Remaining external gates

1. **Remote-build artifact confirmation:** apply the corrected template to the bclone mirror, rerun it, and inspect the package archive, audit report, and environment record.
2. **Independent Arch reviewer:** obtain an independent review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo`, including roles, permissions, public side effects, disown semantics, and force-push risk.

## Validation limits

- Repository CI validates metadata/local links, Python tests, shell syntax, installer behavior, and Skills CLI file placement. It does not itself build Arch packages.
- The separate mirror test was a disposable Arch container build, not a devtools clean-chroot build.
- The bclone package was built but was not installed or runtime-tested, and its archive audit artifact has not yet been inspected.
- OpenCode behavior was tested only for the recorded discovery/routing scenario; Claude Code runtime loading remains unverified.
- The validator intentionally supports a constrained YAML/Markdown subset, not the full YAML or CommonMark specifications.
- No automated monitoring is configured.

## Next exact actions

1. Complete the corrected bclone mirror run and inspect the resulting artifacts.
2. Obtain the independent Arch packager review.
3. Keep PR #1 draft until those gates are complete; then re-check exact-head CI and request final owner authorization before any merge.

## Safety

Never merge PR #1, change \`main\`, publish to AUR/official Arch/custom repositories, change package ownership, create a tag/release, or perform privileged official package transitions without explicit approval and verified permissions. Never store credentials, private keys, passwords, tokens, or signing keys in repository files.
