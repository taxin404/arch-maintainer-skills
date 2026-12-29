---
name: aur-helpers
description: "Uses and compares Arch Linux AUR helpers such as yay, paru, pikaur, and aura for searching, reviewing PKGBUILDs, building, installing, and upgrading AUR packages. Use when a user mentions an AUR helper or wants a helper-based workflow."
---

# AUR helper workflows

AUR helpers are not supported by Arch Linux. They automate parts of the AUR workflow but do not make an AUR PKGBUILD trustworthy. Some also act as pacman wrappers and may introduce unsafe flags or surprising behavior. Review the recipe and understand the transaction before approving it. See [helper safety and selection](references/helper-safety.md) and the live ArchWiki comparison table.

## Important distinction

Official repository packages are signed binary packages managed by pacman. AUR packages are user-submitted build recipes. An AUR helper typically retrieves a PKGBUILD, asks makepkg to build it, and installs the resulting archive.

Helpers do not replace source verification, PKGBUILD review, dependency auditing, or package testing.

## yay

Common operations (confirm flags with the installed version's `yay --help` and man page):

```sh
# Search
yay -Ss keyword

# Install package as part of a full system upgrade
yay -Syu package-name

# Upgrade official and AUR packages
yay -Syu

# Download PKGBUILD without installing
yay -G package-name

# Remove package and unneeded dependencies
yay -Rns package-name
```

## paru

Common operations (confirm flags with `paru --help` and its man page):

```sh
# Search
paru -Ss keyword

# Install as part of a full system upgrade
paru -Syu package-name

# Upgrade
paru -Syu

# Download PKGBUILD for inspection
paru -G package-name

# Remove package and unneeded dependencies
paru -Rns package-name
```

## Other helpers

- **pikaur** is implemented in Python. Check the current project documentation for its option syntax.
- **aura** distinguishes official-repository operations (`-S`) from AUR operations (`-A`). For example, `aura -A package-name` installs an AUR package and `aura -Au` updates AUR packages. Aura 4.x handles privilege escalation internally, so do not prefix it with `sudo`; confirm `aura --version` because older major versions differ. See the current [Aura usage guide](https://fosskers.github.io/aura/aur.html).
- Helper names and behavior can change. Do not copy old config keys or flags without verifying them against current upstream documentation.

## Review before installation

Use a helper's PKGBUILD print/review feature when available, but do not assume every helper provides complete review or diffs. For a reliable manual review, clone/download the AUR Git repository directly and inspect:

- The full PKGBUILD and every referenced local file.
- Source URLs, checksums, PGP keys, and VCS selectors.
- Install hooks, patches, build commands, and package() behavior.
- Runtime/build/test dependencies.
- Package archive contents and transaction summary.

Do not pass `--noconfirm` in an ordinary interactive workflow. Never use options that skip checksums, signatures, or dependency checks merely to force installation. AUR helper commands do not make partial system upgrades safe: do not run database-only sync and then selectively install packages.

## Search scope

Helpers may search official repositories, the AUR, or both. Check the installed helper's options and make the source explicit when comparing candidates. A search result does not prove that a package is maintained, safe, or current.

## Troubleshooting

When a helper fails:

1. Capture the exact command, helper version, and first meaningful error.
2. Determine whether the failure came from database sync, AUR Git retrieval, dependency resolution, makepkg, or pacman installation.
3. Reproduce with direct Git/makepkg commands when safe.
4. Use the relevant troubleshooting steps in [aur-troubleshooting](../aur-troubleshooting/SKILL.md).
5. Do not delete all caches or disable verification as a first response.

## Detailed reference

See [helper safety and selection](references/helper-safety.md) for review policy, wrapper risks, current capability checks, and AUR-versus-pacman distinctions.

## References

- [yay](https://github.com/Jguer/yay)
- [paru](https://github.com/Morganamilo/paru)
- [pikaur](https://github.com/actionless/pikaur)
- [aura](https://github.com/fosskers/aura)
- [Aura User Guide: installing AUR packages](https://fosskers.github.io/aura/aur.html)
- [Aura User Guide: v3 to v4 migration](https://fosskers.github.io/aura/migration.html)
