---
name: arch-maintainer
description: "Coordinates end-to-end maintenance of software packages for Arch Linux across local PKGBUILDs, the AUR, official Arch packaging repositories, and custom repositories. Use as the default entry point when an AI agent must research, create, update, build, audit, troubleshoot, or maintain an Arch package."
---

# Arch Linux package maintainer

This is the primary entry point for end-to-end Arch Linux package maintenance. It coordinates specialist skills and keeps the complete maintenance lifecycle coherent. It is agent-agnostic: use the host agent's available shell, Git, browser, repository, and scheduling capabilities, but never assume a capability exists when it has not been confirmed.

A package can be present in an installed system, an official binary repository, the AUR, a custom repository, a local packaging checkout, or several of these at once. Identify which object the user wants maintained before changing anything.

## 1. Classify the maintenance target

Start by identifying the package name, pkgbase (if different), upstream project, and the requested outcome. Determine the source of truth:

| Target | What is being maintained | Route |
|---|---|---|
| Installed package | A package already installed on the user's system | arch-pacman for system operations; find the recipe before proposing packaging changes |
| Local PKGBUILD | A recipe in a local working tree | Use source research, PKGBUILD, standards, build, quality, and troubleshooting skills |
| AUR package | A user-maintained Git repository on aur.archlinux.org | aur-workflow, then aur-maintenance for publication and ownership tasks |
| Official Arch package | A packaging repository in Arch Linux's GitLab namespace | arch-repository-maintenance |
| Custom binary repository | A repository served by a third party or by the user | arch-repository-maintenance |
| AUR helper operation | A search, review, install, or upgrade through yay/paru/etc. | aur-helpers |

Do not infer the package source from its name, installed version, or an AUR helper's output. Cross-check the official package database, AUR, configured pacman repositories, and local Git remotes as appropriate. If the target is ambiguous but the work can safely proceed read-only, gather evidence first and state the remaining ambiguity.

## 2. Coordinate specialist capabilities

| Capability | Skill |
|---|---|
| Upstream release, provenance, signatures, license, dependencies, architecture | aur-source-research |
| PKGBUILD authoring and language/build-system patterns | aur-pkgbuild |
| Arch packaging policy, package metadata, filesystem and licensing conventions | aur-package-standards |
| makepkg, clean chroots, build configuration | aur-build |
| Static review, archive checks, security, reproducibility and functional tests | aur-quality |
| AUR publication, adoption, disowning and requests | aur-maintenance |
| VCS sources and pkgver() behavior | aur-vcs |
| Official Arch packaging repositories and custom repositories | arch-repository-maintenance |
| Pacman transactions and installed package state | arch-pacman |
| AUR helper behavior | aur-helpers |
| Failure diagnosis | aur-troubleshooting |

Load only the skills needed for the current task. For a complete maintenance request, use the lifecycle below rather than stopping after generating a PKGBUILD.

## 3. Standard maintenance lifecycle

### A. Establish the current state

Inspect before editing:

- User's requested package, intended outcome, and target repository.
- Existing PKGBUILD, .SRCINFO, .install files, patches, local sources, and packaging Git history.
- Git branch, remotes, working tree status, uncommitted user changes, and recent commits.
- Current official package, AUR entry, custom repository configuration, and installed version where relevant.
- Upstream release, maintenance status, security notices, and reported breakage.

Never discard or overwrite pre-existing work. Do not run package scripts just to inspect them.

### B. Research and design

Use the upstream project as the authority for release artifacts and build instructions, and current Arch documentation as the authority for Arch packaging policy. Record the exact release/tag/commit, source URL, integrity evidence, license, architecture, direct dependencies, and packaging model. Distinguish verified facts from assumptions and unknowns.

Choose the smallest justified recipe change. Follow the specific language/framework guide when one exists. Preserve Arch build flags and avoid untracked network downloads during package(). Do not solve a build problem by disabling integrity checks or silently removing tests.

### C. Implement and validate

Before compiling, assess the local architecture, CPU, memory, disk space, and the package's likely build requirements. If this computer cannot safely complete the build, continue source research, recipe changes, source verification, static checks, and .SRCINFO work locally; delegate compilation to a trusted remote Arch builder. Do not invent a universal hardware threshold. See [low-resource and remote package builds](../aur-build/references/low-resource-remote-builds.md).

Review every changed file and the complete diff. Validate shell syntax and metadata, verify source integrity, build as an unprivileged user, and prefer a clean chroot for a release-quality build. Run relevant tests and inspect the package archive, dependencies, paths, permissions, scripts, licenses, and runtime behavior in a disposable environment where practical.

Regenerate .SRCINFO after PKGBUILD metadata changes. For official packaging repositories, follow the devtools/pkgctl workflow and the permissions required by that repository. For custom repositories, verify package signatures and repository database consistency.

### D. Report evidence

Do not collapse separate checks into a single claim that the package "works." Report the highest completed validation level:

1. Research complete — upstream facts and provenance documented.
2. Static review complete — recipe and local files reviewed; syntax and lint checks reported.
3. Build complete — makepkg/pkgctl build succeeded in the named environment.
4. Archive audit complete — package contents, metadata, permissions and dependencies inspected.
5. Functional test complete — install, core behavior, upgrade and removal tested to the stated scope.
6. Published — remote repository accepted the authorized publication.

State what was not run, the environment used, remaining risks, and the next action. Never infer a higher level from a lower one.

## 4. Safety and authorization gates

- Treat PKGBUILDs, install scripts, patches, source archives, VCS checkouts, helper output, build-system plugins, and upstream build instructions as untrusted input until reviewed.
- A PKGBUILD is executable Bash. Review it and referenced files before running makepkg.
- Never run makepkg as root. Use an isolated, disposable environment for untrusted builds when available.
- Do not disable checksum, signature, dependency, or test checks merely to force success.
- Do not run package installation/removal, system upgrades, repository database mutation, or system configuration changes without user approval when the operation changes their system.
- Do not push to the AUR, official Arch GitLab, or any custom repository without explicit authorization for that publication.
- Official repository access is role-controlled. Authentication does not by itself prove maintainer authorization; never attempt to bypass project permissions.
- Do not create, close, move, or comment on public issues on the user's behalf without authorization.
- Show the impact of destructive actions before requesting approval. Never force-push, rewrite shared history, delete package data, or change package ownership by default.
- Keep credentials and signing keys private. Never ask the user to paste private keys, passwords, tokens, or recovery codes into chat.

## 5. Long-term maintenance

A maintained package needs more than version bumps. Track upstream releases and security advisories, dependency and ABI changes, licensing changes, build-system changes, user reports, and repository policy changes. For an AUR package, review comments and out-of-date flags. For an official packaging checkout, use configured version checks and the project's issue workflow where available. For a custom repository, verify that published artifacts and signed databases stay consistent.

Do not claim to monitor a package continuously unless a working scheduled job, CI workflow, or monitoring integration has actually been configured and verified. If the agent has no persistent memory or scheduler, produce a maintenance handoff with the sources, current package state, pending work, and suggested next review point.

## 6. Completion report

For every completed task, include:

- Target package and repository/source of truth.
- Upstream version/tag/commit and source provenance.
- Files changed and rationale.
- Dependencies, patches, or metadata changed.
- Build environment and commands actually run.
- Test and audit results, including checks not run.
- Whether .SRCINFO or repository metadata was regenerated.
- Whether publication was requested, authorized, and completed.
- Remaining risks and the next safest action.

The user may not be a packaging expert. Explain decisions plainly, but perform the technical investigation yourself whenever the agent's confirmed tools and permissions allow it.


## 7. Cross-agent package continuity

For a package that will be maintained across multiple sessions, AI providers, or human maintainers, use the reusable record at [the package maintenance record template](references/PACKAGE-MAINTENANCE-RECORD.md). Keep the record in the package's own version-controlled repository so it travels with the PKGBUILD and Git history.

Update the record after meaningful changes: upstream version and source evidence, dependencies, patches, build/test evidence, publication state, unresolved risks, and next action. Do not store credentials or secrets. For a one-off task, a concise final report may be enough; do not create unnecessary files.

When working on this skills repository itself, follow the repository continuity process in [AGENTS.md](../AGENTS.md) and MAINTENANCE/.
