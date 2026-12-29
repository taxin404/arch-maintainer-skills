# Maintenance monitoring and review cadence

This document defines a manual, evidence-backed review process. **It does not configure or claim to run an automated monitor, scheduled job, CI watcher, or package-update service.** No background monitoring should be claimed unless a real mechanism is configured, tested, and visible to the package maintainer.

## 1. Project-level review

Review this skills repository at least every 30 days while it is actively maintained, and immediately before preparing a new release or telling users that a policy-sensitive workflow is ready.

Check these primary sources:

| Area | Source | What to review |
|---|---|---|
| Arch package policy | [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines) | General and specialist packaging rules, licensing, filesystem, dependencies |
| AUR policy | [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines) | Eligibility, package-source licensing, requests, maintainer behavior |
| Official promotion | [Package Maintainer guidelines](https://wiki.archlinux.org/title/Package_Maintainer_guidelines) | Roles, repository admission, popularity/exception policy |
| Build tooling | [PKGBUILD(5)](https://man.archlinux.org/man/PKGBUILD.5), [makepkg(8)](https://man.archlinux.org/man/makepkg.8) | Fields, source types, function behavior, command options |
| Official repository tooling | [devtools manuals](https://man.archlinux.org/man/pkgctl.1) | pkgctl subcommands, permissions, side effects, release semantics |
| Distro changes | [Arch news](https://archlinux.org/news/) | Manual interventions, ecosystem or repository changes |
| Skill format | [Agent Skills specification](https://agentskills.io/specification) | Frontmatter and discovery format |
| Install tooling | [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | Node requirement, install/update flags, supported agents |

When policy or documentation changes, distinguish the page's last-updated date from the date a rule took effect or an event occurred. Verify version-sensitive flags against the installed tool's help/man page before updating examples.

## 2. Package-level review

For each package a maintainer actually owns, maintain a package record in that package's Git repository. Record at minimum:

- Canonical upstream repository and release/security advisory sources.
- Current packaged version, tag/commit, and source URLs.
- Date last reviewed and next planned review date.
- Known maintainer comments, build failures, issue reports, ABI changes, and pending fixes.
- The exact validation level reached and the next action.

Suggested cadence:
- **Within 24–72 hours:** assess a credible security advisory affecting the package; response time depends on severity and upstream fixes.
- **At each upstream release:** assess whether an update is needed; do not blindly update metadata or publish automatically.
- **Every 30 days:** review actively maintained packages for upstream activity, AUR feedback, and relevant Arch changes.
- **Every 90 days:** review low-activity packages that have no release or security activity, or sooner when a relevant issue arises.

These are suggested human review intervals, not Arch policy or an automated service-level guarantee. Package maintainers should adapt them to package criticality and upstream release cadence.

## 3. Review procedure

1. Read the package's last maintenance record and inspect its Git branch, remotes, changes, and current published version.
2. Check authoritative upstream release notes, source repository activity, security advisories, and project support status.
3. Check official Arch package state and the AUR state separately where applicable.
4. Review AUR comments/out-of-date flags or the official project's issue/review workflow where applicable.
5. Identify dependency ABI/soname changes, toolchain changes, license changes, source changes, and build/runtime regressions.
6. If a change is needed, research and prepare a candidate update. Do not modify or publish public repositories without the maintainer's authorization.
7. Record checked URLs, dates, observed events, decisions, and the next review point in the package record and Git history.

## 4. Evidence and automation boundary

A one-time source lookup is not continuous monitoring. A CI workflow that validates this skills repository is not a package-update monitor. A reminder or scheduled task is not active unless it exists, has been enabled, and its execution has been verified.

Automation may later be added for read-only notifications, but it must:
- identify the exact upstream/package being watched;
- use a supported, tested scheduler or CI mechanism;
- avoid credentials in logs and repository files;
- report failures and stale data;
- never automatically push package updates, accept license changes, alter ownership, or publish.

Until such a system has been configured and tested, use the manual review process above.
