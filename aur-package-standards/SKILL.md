---
name: aur-package-standards
description: "Applies Arch Linux package conventions and AUR submission rules, including naming, versioning, dependencies, architecture, filesystem layout, licensing, package relations, and maintainership etiquette. Use to review a package design against current policy."
---

# Arch package standards and AUR policy

Use this skill as a policy checklist. Arch packaging conventions and AUR rules can change; verify version-sensitive behavior against current Arch documentation and the installed man pages before finalizing a package.

## AUR eligibility

Before creating a package:

1. Check the official Arch package database. Do not submit a duplicate of a package in an official binary repository. If the official package is outdated or broken, use the official bug-reporting process.
2. Search the AUR for an existing package. Do not create duplicates; contact the current maintainer or use the supported adoption/request process when appropriate.
3. The package must be useful to other users and must not be malicious, harmful, or designed to break systems.
4. AUR packages are build recipes, not binary package uploads. Submit the PKGBUILD and its required source files.
5. AUR submissions must support x86_64. Use `arch=('any')` only when the packaged content is genuinely architecture-independent.

If an alternate package adds a distinct feature or patch to software in the official repositories, use a distinct package name and appropriate `conflicts` and, when dependency compatibility requires it, `provides`. Explain the difference clearly.

Do not use `replaces` as a generic conflict declaration; reserve it for package renames.

## Naming and versioning

- Use lowercase package names with allowed package-name characters.
- Keep names concise and recognizable.
- Use suffixes such as `-git`, `-svn`, or `-hg` for development snapshots where appropriate.
- Use `-bin` when the package installs upstream-provided prebuilt binaries and the naming convention is appropriate.
- Do not append upstream version numbers to package names without a compelling parallel-installability or compatibility reason.
- `pkgver` must be compatible with makepkg version parsing and pacman version comparison.
- `pkgrel` starts at 1 for a new upstream version and increments for packaging-only changes to that version.
- Use `epoch` only to correct otherwise impossible version ordering.

Do not compare versions lexically. Use Arch version comparison tools or pacman's version semantics.

## Architecture

- AUR packages must support x86_64.
- Use `arch=('any')` only for architecture-independent files such as pure scripts, documentation, or data.
- Compiled binaries, native language extensions, and architecture-specific assets are not `any`.
- Do not claim support for architectures you have not verified.

## Dependency policy

| Field | Meaning |
|---|---|
| `depends` | Required to run the installed package |
| `makedepends` | Required only to build |
| `checkdepends` | Required only to test |
| `optdepends` | Optional runtime feature or integration |
| `provides` | Virtual/alternate package capability |
| `conflicts` | Cannot be installed alongside this package |
| `replaces` | Package rename/migration metadata |

Keep runtime and build dependencies separate. Do not list base-devel members redundantly. Use official package names and verify that each dependency is actually required. Optional dependencies should state what feature they enable.

## Filesystem policy

Follow the Arch filesystem hierarchy:

- `/usr/bin` for executable commands.
- `/usr/lib` for shared libraries and architecture-specific support files.
- `/usr/share` for architecture-independent data.
- `/usr/share/doc` for package documentation when not covered by standard install conventions.
- `/etc` only for system-wide configuration.
- Avoid `/usr/local`, arbitrary top-level directories, and writing directly into a running host during build.

Do not bundle files that belong to another package unless the package intentionally provides a private runtime. Do not ship world-writable files, unnecessary SUID/SGID permissions, build artifacts, caches, or test-only files.

## Configuration and services

- Ship default configuration files; do not overwrite existing user configuration during upgrades.
- Use pacman backup semantics where a file in /etc must be preserved.
- Install systemd unit files but do not enable or start services during package installation.
- Do not create system users, modify firewall rules, or perform network setup unless the package has a narrowly justified, documented mechanism.
- Keep install hooks idempotent and limited to required package integration.

## Licensing

Keep two licensing concepts separate:

1. The PKGBUILD `license=()` field describes the packaged upstream software and its applicable license identifiers.
2. The PKGBUILD, patches, install files, and other packaging-source materials need a license that permits redistribution. AUR guidance asks maintainers to include a package-source license; 0BSD is a common permissive choice for packaging files.

Do not set the software's `license=()` to 0BSD merely because the PKGBUILD is licensed under 0BSD. Do not relicense upstream code, assets, or patches without permission. If the project contains multiple components with different terms, represent them accurately and explain the situation.

Use SPDX identifiers where applicable. For a genuine dual-license choice, use an SPDX expression in the package metadata supported by current Arch tooling; do not list unrelated licenses as though both apply to every file.

## Package quality and etiquette

- Follow upstream release naming and do not invent pkgver values.
- Keep PKGBUILDs simple, readable, and reviewable.
- Avoid unneeded patches; document every local patch.
- Never execute arbitrary code as root during build.
- Do not disable signature or checksum verification to hide a failed check.
- Do not modify the user's system from prepare(), build(), check(), or package().
- Do not submit software already in official repositories.
- Respond to user reports and flagged-out-of-date reports with evidence.
- If you can no longer maintain a package, use the AUR's disowning or request process.

## Review checklist

- [ ] No duplicate exists in official repositories or AUR.
- [ ] Package is useful and supports x86_64.
- [ ] Name, pkgver, pkgrel, and arch are correct.
- [ ] Runtime/build/test dependencies are classified correctly.
- [ ] Sources are authentic and integrity is verified.
- [ ] License metadata reflects upstream terms.
- [ ] Packaging source files carry an appropriate license.
- [ ] Files are installed into standard paths.
- [ ] Configuration and services are handled safely.
- [ ] PKGBUILD and .SRCINFO agree.

## Primary references

- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [Filesystem hierarchy](https://wiki.archlinux.org/title/Arch_filesystem_hierarchy)
