# Arch packaging policy reference

Use this as a review checklist alongside the live [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines), [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD), and [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines).

## Package recipe quality

- Keep PKGBUILDs straightforward and reviewable.
- Quote variables that can contain paths or whitespace, especially $srcdir and $pkgdir.
- Keep lines below roughly 100 characters where practical.
- Keep pkgdesc concise (around 80 characters or less) and avoid self-referencing the package name.
- Do not call makepkg's internal helper routines (for example msg, msg2, error, plain, warning); they are internal implementation details and may change. Use printf or echo in the recipe.
- Ensure integrity arrays have correct values and align positionally with source entries.
- Do not retain unnecessary empty metadata arrays or irrelevant packaging files.

## Dependency completeness

The depends array must list every direct, first-level runtime dependency, even when another dependency currently pulls one in transitively. Relying on transitive dependencies can break after a dependency changes its own metadata or after a user removes orphan packages.

- depends: required at runtime; it is also assumed available while building.
- makedepends: needed only to build the package.
- checkdepends: needed only to run check().
- optdepends: optional features that are not required for the package to function generally; each entry should explain the feature it enables.

Do not duplicate packages supplied by base-devel in makedepends/checkdepends. Add the required VCS client (git, svn, etc.) when the PKGBUILD uses that source type. Use optdepends for optional capabilities instead of listing them in depends or putting a long list of optional features in an .install message.

Inspect script shebangs, ELF dynamic metadata, documentation, build manifests, and runtime plugin loading. namcap is useful but heuristic; it does not prove dependency completeness.

## Architecture and names

- AUR submissions must support x86_64.
- Use arch=('any') only when all packaged outputs are architecture-independent. Native extensions, ELF executables, compiled Go/Rust/C/C++, and prebuilt binary payloads are architecture-specific.
- Use package names appropriate to the upstream ecosystem and the actual package role. Read the matching specialist guide for Python, Node.js, Java, Go, fonts, DKMS, Electron, kernel modules, or other specialized content.
- Do not use replaces except for package renames.
- Use conflicts for incompatible alternatives; use provides only when the package truly satisfies a capability/name another package depends on.

## Filesystem and install behavior

Follow Arch's filesystem hierarchy and package etiquette. Avoid /usr/local, arbitrary root-level paths, embedded build directories, temporary files, and files owned by another package.

- Install executables in /usr/bin, libraries in /usr/lib, shared data in /usr/share, and configuration in /etc only when it is genuinely system-wide.
- Preserve existing user configuration during upgrades. Use pacman backup handling only for real config files.
- Do not enable/start services, create users/groups, change firewall/system settings, or overwrite user data during package installation unless there is a narrowly justified and documented mechanism.
- Do not use package hooks as a substitute for a service manager.
- Keep install scripts short and idempotent. They execute during a pacman transaction on the target system, not in a build sandbox.
- Avoid bundling libraries that should be system dependencies; check license obligations and ABI/runtime needs for libraries that intentionally remain private.

## Licensing: three separate layers

1. PKGBUILD license array: describes the upstream software and uses SPDX-compatible identifiers/expressions.
2. AUR package-source license: licenses the PKGBUILD and other package-recipe source material. AUR submission guidance asks for LICENSE and/or REUSE.toml and encourages the Arch package-source policy, 0BSD.
3. Third-party files: copied upstream patches, icons, fonts, assets, or source retain their actual upstream license. Do not apply 0BSD to content you did not author or cannot relicense.

For Arch package-source policy alignment, use the Arch-specific 0BSD LICENSE and REUSE.toml, and run pkgctl license check. Use pkgctl license setup as a starting point, then manually review all generated annotations. Packages without an appropriate package-source license or with a non-0BSD packaging-source license are not eligible for promotion to official repositories per the AUR submission guidance.

## Package signing and source integrity

- Prefer upstream signatures where offered and independently verify the full primary-key fingerprint.
- Use upstream-published checksums when available.
- A locally calculated checksum confirms downloaded bytes but does not authenticate the publisher.
- Do not use SKIP to hide a release checksum mismatch. VCS checkouts are a common justified SKIP case.
- Keep source filenames unique when using shared SRCDEST.
- Never use short key IDs as a trust anchor.

## Reproducibility

Use stable source inputs, fixed dependency versions/lockfiles where supported, deterministic build settings, and no wall-clock time injection. Arch guidance documents SOURCE_DATE_EPOCH for upstream tools that need a source timestamp; it must come from stable source metadata, not date +%s at build time.

Use makerepropkg or the current repro tooling only when inputs and environment can be compared meaningfully. A single successful build is not evidence of reproducibility.

## Primary references

- [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [Pacman package signing](https://wiki.archlinux.org/title/Pacman/Package_signing)
- [Reproducible builds](https://wiki.archlinux.org/title/Reproducible_builds)
