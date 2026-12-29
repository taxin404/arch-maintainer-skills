# AUR helper safety and selection

Arch Linux does not support AUR helpers. They automate parts of AUR use but do not make PKGBUILDs safe, and some helpers are also pacman wrappers that may introduce flags or behavior users would not select themselves.

## Manual knowledge remains mandatory

Before using a helper, understand how to:
1. Find a package in the AUR.
2. Clone/download its Git repository.
3. Read the PKGBUILD and all referenced local files.
4. Verify sources and checksums/signatures.
5. Build as an unprivileged user with makepkg.
6. Install the resulting package archive with pacman.

The helper should automate repetitive work, not replace review or understanding.

## Review workflow

- Enable the helper's PKGBUILD review and diff view when available, but verify the current ArchWiki comparison table: review and diff capabilities vary by helper and release. The current table lists Aura's automatic file review as unavailable and its diff view as partial.
- For a complete review, clone/download the AUR Git repository directly and inspect the PKGBUILD plus every referenced patch, .install script, source selector, and dependency. Do not treat a helper's summary as proof that all build files were reviewed.
- Read the full pacman transaction before confirming.
- Prefer a clean build or clean chroot when supported.
- Keep repository updates and AUR rebuilds within a full system-upgrade workflow; do not use database-only sync followed by selective package installation.
- Do not use --noconfirm or flags that skip dependencies, checksums, or PGP checks during ordinary interactive installs.
- Do not assume the helper will always show a complete or accurate diff; verify manually.

## Helper-specific cautions

- yay is written in Go.
- paru is written in Rust.
- pikaur is written in Python.
- aura is written in Rust and distinguishes official repository operations (`-S`) from AUR operations (`-A`). Aura 4.x no longer requires the user to run it with `sudo`; it prompts internally when privilege is needed. Verify the installed major version with `aura --version` before applying this rule to older installations.
- CLI options and config keys change. Verify with the installed helper's --help/man page and official project docs; do not copy historical configuration examples without checking.
- AUR helper comparison tables on ArchWiki are maintained and may change. Use the live table for current review/diff/parser/solver support and unsafe flags; do not copy a static capability matrix into this repository.

## AUR helper and pacman distinction

Pacman installs prebuilt packages from configured binary repositories and local package archives. AUR helpers retrieve build recipes, call makepkg, resolve AUR dependencies, then invoke pacman to install resulting archives. Some helpers wrap pacman more broadly; inspect their options and the transaction they produce.

An AUR package may need rebuilding after a shared-library ABI/soname change even if the AUR package's own upstream version has not changed.

## References

- [AUR helpers](https://wiki.archlinux.org/title/AUR_helpers)
- [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository)
- [Partial upgrades](https://wiki.archlinux.org/title/Partial_upgrade)
- [yay](https://github.com/Jguer/yay)
- [paru](https://github.com/Morganamilo/paru)
- [pikaur](https://github.com/actionless/pikaur)
- [aura](https://github.com/fosskers/aura)
- [Aura User Guide: installing AUR packages](https://fosskers.github.io/aura/aur.html)
- [Aura User Guide: v3 to v4 migration](https://fosskers.github.io/aura/migration.html)
