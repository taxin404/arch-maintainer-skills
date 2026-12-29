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

## Work completed in the current pass

- Reviewed all skill and reference documents for unsafe guidance, command semantics, routing, policy scope, and contradictions.
- Rechecked current Arch package/AUR policy, Node.js package guidance, PKGBUILD(5), pkgctl repo creation, pkgctl AUR retirement, pkgctl licensing, Agent Skills format, and Skills CLI command behavior.
- Added worked examples for stable source, VCS, prebuilt binary, split, and service packages in \`aur-pkgbuild/references/worked-examples.md\`. These are deliberately non-buildable until project-specific facts are verified.
- Added \`MAINTENANCE/MONITORING.md\` for manual review cadence. No automated scheduler or monitoring service is configured.
- Added \`MAINTENANCE/RELEASE-CHECKLIST.md\`.
- Tightened Node.js package guidance so the simple npm package-stage example uses offline mode; dependency graphs must be staged in a reviewed earlier phase.
- Clarified \`pkgctl repo create\` requires GitLab API authentication and creates a Git packaging project; it does not approve a binary-repository promotion or grant maintainer authority.
- Clarified Skills CLI \`--all\`, \`-a/--agent\`, and the difference between installing skill files and verifying client loading.
- Documented progressive-disclosure boundaries in \`MAINTENANCE/DECISIONS.md\`.
- Updated README, CHANGELOG, BACKLOG, WORKLOG, and STATUS.

## Latest known repository state

At handoff preparation:
- Feature branch head: \`454620abd34d8bba3361b01d75ab80246871fe0f\`.
- PR #1 head matches that SHA; base is \`main\`; PR state is open, draft=true, merged=false.
- Push Actions run \`52472614320\` was queued for commit \`9dfa1412558eee99d6c21359760faa7f96200920\`.
- Push and pull-request Actions runs both completed successfully for commit \`7a01ca77a2f7aab7f8b7d9414372cfc072b11821\` (runs \`52472549172\` and \`52472555614\`).
- Earlier successful runs also covered the Node.js offline guidance and repo-boundary/CLI documentation commits.
- The handoff/status writes may themselves advance the branch. **Always query the live branch head and confirm both push and PR Actions for that exact SHA before claiming final CI success.**

## Remaining external gates

These are not documentation tasks that can be honestly marked complete from this environment:

1. **Two-client compatibility test:** install the collection and verify actual loading of \`arch-maintainer\` plus a specialist skill in two real compatible AI clients. This environment has no client binaries and only Node.js 22.16; current Skills CLI requires Node.js 22.20 or newer. Record client/CLI versions and observed results. File installation alone is not proof of loading.
2. **Independent official-workflow review:** obtain an Arch packager/Package Maintainer review of \`pkgctl repo create\`, AUR-to-official promotion, and \`pkgctl aur drop-from-repo\`. The repo's own manual/source audit is not independent review.
3. **GitHub repository metadata:** manually update Settings → General:
   - Description: \`Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories.\`
   - Topics: \`agent-skills\`, \`arch-linux\`, \`package-maintenance\`, \`aur\`, \`pkgbuild\`, \`ai-agents\`.
   The connected GitHub tool available in this environment can read repository metadata but does not expose a repository-description/topics write operation.

See \`MAINTENANCE/BACKLOG.md\` for acceptance criteria and \`MAINTENANCE/RELEASE-CHECKLIST.md\` for the complete collection release path.

## Validation limits

- CI checks metadata/local links, Python regression tests, shell syntax, and installer behavior. Verify the exact live head.
- The validator intentionally supports a constrained YAML/Markdown subset, not the full YAML or CommonMark specifications.
- No real Arch package was built, installed, runtime-tested, or published during this skills-authoring work.
- No AUR package, official Arch repository, custom repository, Git tag, or GitHub release was changed.
- No automated monitoring is configured.

## Next exact actions

1. Query the current branch and PR head; wait for the new push/PR Actions runs and inspect the exact-head conclusions.
2. If CI passes, update the PR description to reflect the new files and current validation result; keep PR #1 draft until external gates and owner review are satisfied.
3. Complete the two-client install/load test, independent Arch maintainer review, and manual GitHub metadata update.
4. Only after those gates, review PR #1 and ask the owner to authorize merge/release.

## Safety

Never merge PR #1, change \`main\`, publish to AUR/official Arch/custom repositories, change package ownership, create a tag/release, or perform privileged official package transitions without explicit approval and verified permissions. Never store credentials, private keys, passwords, tokens, or signing keys in repository files.
