---
name: arch-pacman
description: "Explains and applies safe pacman workflows for installing, upgrading, querying, removing, and troubleshooting Arch Linux packages and package databases. Use for system package-management tasks, not for authoring PKGBUILDs."
---

# Pacman operations

Pacman changes the system package database and installed files. Prefer a full upgrade, inspect transactions, and explain high-impact operations before running them.

## Core safety rules

- Never use `pacman -Sy package` as a routine install command. Refreshing databases without upgrading the system creates an unsupported partial-upgrade state.
- Use `pacman -Syu` for a full system upgrade, including when installing a repository package: `pacman -Syu package-name`.
- Read the transaction summary before confirming.
- Never delete /var/lib/pacman/db.lck while a package-manager process is active.
- Do not disable package signature verification as a routine workaround.
- Use `--noconfirm` only in intentionally automated environments with a controlled transaction plan.

## Install and upgrade

```sh
# Full system upgrade (recommended normal update)
sudo pacman -Syu

# Install package while performing a full upgrade
sudo pacman -Syu package-name


# Install a local package archive (only after the system is fully upgraded)
sudo pacman -U ./package.pkg.tar.zst

# Download packages without installing
sudo pacman -Sw package-name
```

Do not use sync database refresh alone as a substitute for upgrading. The `-n/--nosave` option in `-Rns` suppresses `.pacsave` preservation for files marked as package backups; copy any modified configuration files you need before using it. For a local archive with `-U`, first make sure the system is already fully upgraded; do not refresh sync databases separately and then install a single local archive into a partially upgraded system. Review every proposed removal/replacement before confirming.

## Remove packages

```sh
# Remove package; keep dependencies
sudo pacman -R package-name

# Remove package and dependencies no longer required by others
sudo pacman -Rs package-name

# Remove package and unneeded dependencies; do not preserve modified backup files as .pacsave
sudo pacman -Rns package-name

# List orphan packages before deciding what to remove
pacman -Qdt
```

Explain the effect before using recursive or cascade removal. `pacman -Rc` recursively removes the target and packages that depend on it; it can remove large parts of a desktop environment. It is not a normal "force remove" option.

Do not recommend `-Rdd` or `--nodeps` unless there is a specific, diagnosed recovery scenario and the user understands the resulting dependency inconsistency.

## Search and query

```sh
# Search official sync repositories
pacman -Ss keyword

# Search installed packages
pacman -Qs keyword

# Installed package details
pacman -Qi package-name

# Sync repository package details
pacman -Si package-name

# List files owned by a package
pacman -Ql package-name

# Identify which installed package owns a file
pacman -Qo /path/to/file

# List explicitly installed packages
pacman -Qe

# List foreign packages not found in configured sync databases (often AUR or locally built; not AUR-only)
pacman -Qm

# List packages not required by others
pacman -Qdt
```

## Cache management

`paccache` is provided by the `pacman-contrib` package. If the command is unavailable, install it as part of a full system upgrade:

```sh
sudo pacman -Syu --needed pacman-contrib
```

Review cache usage before cleanup:

```sh
du -sh /var/cache/pacman/pkg
paccache -d
```

The `-d/--dryrun` option previews candidate packages; only use `paccache -r` after reviewing the candidates. Avoid indiscriminate deletion when a downgrade may be needed.

## Database and lock troubleshooting

1. Check whether pacman, an AUR helper, or a package front-end is still running.
2. Inspect process state and logs.
3. Only consider removing db.lck after confirming no package-manager process is active and the lock is stale.
4. Resume the interrupted transaction with the appropriate package-manager recovery steps; do not run concurrent package operations.

Never remove a live lock file to "fix" a busy package database.

## Repository configuration

The [community] repository was merged into [extra]; do not add the obsolete [community] section to pacman.conf. Consult the current pacman.conf(5) and Arch news before copying repository configuration from old tutorials.

Use current official mirror lists. When changing mirrors, back up the original file and review the resulting configuration.

## AUR distinction

Pacman does not build AUR packages. AUR helpers wrap source retrieval, PKGBUILD review, makepkg building, and package installation. A manually built AUR package can be installed with `pacman -U` after the system is fully upgraded, but the build recipe and sources should be reviewed first.

For AUR helpers, use [aur-helpers](../aur-helpers/SKILL.md). For AUR build failures, use [aur-troubleshooting](../aur-troubleshooting/SKILL.md).

## Primary references

- [pacman(8)](https://man.archlinux.org/man/pacman.8)
- [pacman.conf(5)](https://man.archlinux.org/man/pacman.conf.5)
- [paccache(8)](https://man.archlinux.org/man/paccache.8)
- [Arch news](https://archlinux.org/news/)
