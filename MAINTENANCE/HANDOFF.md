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

## Remaining external gates

1. **Actual client runtime loading:** CI verifies that the Skills CLI copies the files into Claude Code \`.claude/skills/\` and OpenCode \`.agents/skills/\`. It does not launch these apps. The current model environment has no client binaries and Node.js 22.16, below the CLI minimum 22.20. To close this gate, use actual Claude Code and OpenCode installations (or two other supported clients) and record versions plus observed discovery/invocation of \`arch-maintainer\` and a specialist skill.
2. **Independent Arch reviewer:** obtain an Arch packager/Package Maintainer review of \`pkgctl repo create\`, AUR-to-official promotion, and \`pkgctl aur drop-from-repo\`, including roles, project/API permissions, public side effects, disown semantics, and force-push risk. Current manual/source review is not an independent second review.
3. **GitHub repository metadata:** manually update Settings → General:
   - Description: \`Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories.\`
   - Topics: \`agent-skills\`, \`arch-linux\`, \`package-maintenance\`, \`aur\`, \`pkgbuild\`, \`ai-agents\`.
   The available GitHub connector can read repo metadata but does not expose a repository description/topics write action.

See \`MAINTENANCE/BACKLOG.md\`, \`MAINTENANCE/MONITORING.md\`, and \`MAINTENANCE/RELEASE-CHECKLIST.md\` for acceptance criteria and release workflow.

## Validation limits

- CI covers metadata/local links, Python regression tests, shell syntax, installer behavior, and CLI file-copy layouts after final pass.
- The validator intentionally supports a constrained YAML/Markdown subset, not the full YAML or CommonMark specifications.
- No real Arch package was built, installed, runtime-tested, or published during this skills-authoring work.
- No AUR package, official Arch repository, custom repository, Git tag, or GitHub release was changed.
- No automated monitoring is configured.

## Next exact actions

1. Query live branch and PR state; confirm push and pull-request Actions both pass on that exact head.
2. Update PR description with final CI run IDs and the scope of the CLI smoke test. Keep PR draft until external gates and owner review are satisfied.
3. Complete actual client runtime loading, independent Arch maintainer review, and GitHub metadata update.
4. Only after those gates, review PR #1 and request owner authorization for merge/release.

## Safety

Never merge PR #1, change \`main\`, publish to AUR/official Arch/custom repositories, change package ownership, create a tag/release, or perform privileged official package transitions without explicit approval and verified permissions. Never store credentials, private keys, passwords, tokens, or signing keys in repository files.
