---
name: aur-workflow
description: "Coordinates AUR-focused and local PKGBUILD tasks from upstream research through authoring, building, auditing, submission, and maintenance. Use for multi-stage AUR work; use arch-maintainer for workflows spanning official or custom repositories."
---

# AUR workflow coordinator

Use this skill for AUR-centric and local PKGBUILD workflows. For a task spanning local recipes, AUR, official Arch packaging repositories, or custom repositories, start with the broader arch-maintainer skill. This skill remains an AUR-specific router and quality gate; specialist skills contain the detailed procedures. For the AUR-relevant ArchWiki article map and specialist-guide catalogue, consult [the ArchWiki coverage map](references/archwiki-coverage.md). Load only the specialist references relevant to the current task.

## Operating principles

1. Inspect the repository, upstream project, current PKGBUILD, and user goal before proposing changes.
2. Separate verified facts from assumptions. Never invent package metadata, checksums, fingerprints, dependencies, release versions, or AUR state.
3. Prefer current primary sources: upstream release pages and source repositories, ArchWiki, Arch man pages, official Arch project documentation, and the AUR package page.
4. Use the narrowest specialist skills needed. Do not load every skill for a simple question.
5. Preserve user changes. Do not overwrite an existing PKGBUILD, patch, .install file, or repository state without inspecting it first.
6. Never run makepkg as root. Treat package scripts and upstream build instructions as untrusted code until reviewed.
7. Report checks actually run, checks not run, and any remaining uncertainty.

## Route the task

| User task | Skill |
|---|---|
| Identify upstream project, releases, sources, dependencies, or license | [aur-source-research](../aur-source-research/SKILL.md) |
| Create, explain, or refactor a PKGBUILD | [aur-pkgbuild](../aur-pkgbuild/SKILL.md) |
| Check package naming, fields, filesystem layout, or AUR rules | [aur-package-standards](../aur-package-standards/SKILL.md) |
| Download sources, build, configure makepkg, or use clean chroots | [aur-build](../aur-build/SKILL.md) |
| Review PKGBUILD/package security, lint, test, or validate | [aur-quality](../aur-quality/SKILL.md) |
| Submit, update, adopt, disown, or handle AUR requests | [aur-maintenance](../aur-maintenance/SKILL.md) |
| Track a Git/SVN/Hg/Bzr/Fossil development branch or manually retrieve another VCS source | [aur-vcs](../aur-vcs/SKILL.md) |
| Install, upgrade, remove, query, or repair system packages | [arch-pacman](../arch-pacman/SKILL.md) |
| Use yay, paru, pikaur, aura, or another AUR helper | [aur-helpers](../aur-helpers/SKILL.md) |
| Diagnose failed builds, dependencies, signatures, or pacman errors | [aur-troubleshooting](../aur-troubleshooting/SKILL.md) |

## Standard package lifecycle

### 1. Establish the target

Record:

- Upstream project and canonical repository/site.
- Intended package name and whether it is a stable release, VCS build, or prebuilt binary.
- Target architecture and whether the output is architecture-independent.
- Existing official-repository and AUR packages.
- Required files, services, desktop integration, and runtime behavior.

Ask only for missing information that blocks a correct package. Otherwise state reasonable assumptions and continue with research.

### 2. Research upstream

Use [aur-source-research](../aur-source-research/SKILL.md) to identify a stable source archive or pinned VCS source, verify release provenance, locate authoritative checksums/signatures, inspect license terms, and map dependencies. Record the exact upstream release/tag/commit used.

### 3. Design the PKGBUILD

Use [aur-pkgbuild](../aur-pkgbuild/SKILL.md) and [aur-package-standards](../aur-package-standards/SKILL.md). Keep functions minimal, use standard install paths, quote variables, and separate runtime dependencies from build/check dependencies. If the project uses a specialized technology (Python, Go, Rust, Node.js, Electron, Java, fonts, DKMS, kernel modules, web apps, or proprietary software), consult its dedicated Arch package guideline before writing the recipe.

Do not copy an upstream install script blindly. Understand what it changes and translate it into packaging operations where possible.

### 4. Build

Use [aur-build](../aur-build/SKILL.md). Review makepkg configuration, verify source integrity, build as an unprivileged user, and prefer a clean chroot for final validation. Never use `sudo makepkg`.

### 5. Audit and test

Use [aur-quality](../aur-quality/SKILL.md). Review the PKGBUILD before executing it and run ShellCheck plus `namcap PKGBUILD`. First inspect the built archive with safe listing/metadata tools and review extracted file types and ELF interpreters; only then run archive-level namcap dependency analysis, which invokes `ldd`. Test installation/removal in a disposable environment and verify dependencies and packaged paths.

### 6. Prepare AUR metadata and submission

Use [aur-maintenance](../aur-maintenance/SKILL.md) and its [AUR policy and lifecycle reference](../aur-maintenance/references/aur-policy-and-lifecycle.md). Regenerate .SRCINFO after metadata changes, confirm no official/AUR duplicate, verify package-source licensing and maintainer attribution, review the final diff, and push only with explicit authorization.

### 7. Maintain

Monitor upstream changes and user reports. For VCS packages, do not create commits solely to publish new pkgver output when no package recipe change is needed. When maintenance is no longer possible, use the AUR's supported disown/request workflow rather than abandoning the package.

## Safe command policy

- Read a command's man page when flags or behavior are uncertain.
- Prefer inspection and dry-run commands before mutation.
- Never add `--noconfirm`, `--nodeps`, `--skipchecksums`, or `--skippgpcheck` to a normal workflow.
- Avoid partial package database upgrades such as `pacman -Sy package`; use a full system upgrade with installation.
- Do not delete package caches, lock files, or build directories until their contents and ownership are understood.
- Ask before pushing to AUR, deleting branches/files, disowning/adopting packages, or submitting package merge/deletion requests.

## User interaction and execution standard

Assume the user may be an experienced Arch user without being a programmer. Do the technical investigation yourself whenever the available tools and permissions allow it; do not turn the user into the operator of the workflow.

- Inspect the relevant repository, files, command output, and available tool capabilities before asking the user to collect information.
- Explain the decision in plain language first. Define unavoidable packaging terms briefly; do not make the user decode a long technical report.
- Ask only one blocking question at a time. Do not ask the user to choose between implementation details that the agent can decide safely.
- Prefer completing the requested work over giving the user a list of tasks to perform. If direct execution is unavailable, provide one clear copy-and-paste action at a time.
- Before changing files, state the intended scope and preserve unrelated work. Never overwrite user changes.
- Require explicit approval before destructive operations, system-wide installation/removal, publishing to AUR, pushing commits, or changing package ownership.
- Do not claim an operation succeeded until its result has been observed.
- Finish with a short status: what was done, what remains unverified, and the single next action.

## Final response checklist

For a completed packaging task, report:

- Files created or changed.
- Upstream version/tag/commit and source provenance.
- Dependencies added and why.
- Validation/build commands run and their results.
- Whether .SRCINFO was regenerated.
- Any manual tests not performed.
- Exact next step, including whether a remote AUR push is still pending.
