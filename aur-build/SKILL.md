---
name: aur-build
description: "Builds Arch Linux packages with makepkg, configures build environments, verifies sources, manages caches and logs, and uses clean build environments. Use when running or debugging a package build."
---

# Building packages with makepkg

Use makepkg from an ordinary user account. A PKGBUILD is executable shell code; running it as root gives that code unnecessary system-wide authority.

## Preflight

1. Review the PKGBUILD and all referenced install files, patches, and scripts.
2. Ensure `base-devel` is installed.
3. Confirm the package is being built as a non-root user.
4. Review `/etc/makepkg.conf`, user makepkg configuration, and relevant environment variables.
5. Check disk space and available memory.
6. Verify that source URLs and integrity fields are intentional.

Never use `sudo makepkg`. Do not run a build copied from an unknown source without reviewing it first.

## Core commands

```sh
# Verify that sources can be retrieved and integrity checks pass
makepkg --verifysource

# Download and extract sources, then run prepare() without building
makepkg --nobuild

# Build, installing missing dependencies through pacman when configured
makepkg --syncdeps

# Remove leftover work files and directories after a successful build
makepkg --clean

# Clean build directories before the build
makepkg --cleanbuild --syncdeps

# Generate AUR .SRCINFO metadata after reviewing the PKGBUILD
makepkg --printsrcinfo > .SRCINFO

```

All makepkg commands in this section parse or evaluate the PKGBUILD and may retrieve/prepare sources. Review the PKGBUILD and every referenced file before running any of them; they are not safe inspection commands for untrusted recipes. `makepkg --syncdeps` can invoke pacman to install missing dependencies on the host. That changes system state; an agent must obtain user approval before running it if dependency installation has not already been authorized. Prefer a clean chroot for untrusted or reproducible builds.

Check `makepkg --help` and `makepkg(8)` for current flags and semantics. For example, current makepkg provides `--noprepare` to skip the PKGBUILD's `prepare()` function; use it only when that function is not required. Do not confuse it with `--nobuild`, which still runs `prepare()` and stops before `build()`.

## Keep the workflow manageable for the user

- Do not make the user run a sequence of technical commands when the agent can safely inspect or execute the steps with available tools.
- If the user must run something locally, give one copy-and-paste command at a time and explain what it does and what output to expect.
- Do not combine cleanup, package installation, building, and publishing into one opaque command.
- Never ask the user to run a command as root just because it is convenient. Explain which step needs elevated privileges and why.
- After each stage, report whether it actually passed before moving to the next stage.

## Build stages

1. Parse and validate the PKGBUILD.
2. Acquire source files and perform integrity checks.
3. Extract sources and run `prepare()`.
4. Resolve build dependencies when requested.
5. Run `build()` and optional `check()`.
6. Run `package()` to stage files under `$pkgdir`.
7. Generate package metadata and archive.

When a build fails, identify the exact stage and first meaningful error. Later messages are often consequences rather than the root cause.

## Clean and isolated builds

A clean chroot is the preferred final test because it avoids accidentally relying on undeclared packages already installed on the host.

Use current Arch `devtools` documentation and the installed man page for `pkgctl build` or repository-specific helpers. The current convenience workflow uses `pkgctl build` from the PKGBUILD directory; AUR-built dependencies must be built separately and supplied to the chroot as package archives (the ArchWiki documents `-I`). See [the clean-chroot workflow reference](references/clean-chroot-workflow.md). Interfaces change, so confirm the installed version's syntax.

If a clean chroot cannot be used, record that limitation and perform a clean local build after reviewing the host environment. Do not describe a host build as a clean chroot build.

## Configuration

Review these configuration locations:

- `/etc/makepkg.conf`
- `/etc/makepkg.conf.d/*.conf`
- `$XDG_CONFIG_HOME/pacman/makepkg.conf` when supported by the installed version
- `~/.makepkg.conf` where still used

Relevant settings include:

- `MAKEFLAGS` for parallel compilation.
- `BUILDDIR` for build directory placement.
- `PKGDEST` for package output.
- `SRCDEST` for downloaded source cache.
- `LOGDEST` for logs.
- `PKGEXT` for package archive format.
- `OPTIONS` and `BUILDENV` for makepkg behavior.

Do not disable signature verification or strip integrity checks as a convenience. Prefer user-level drop-ins over modifying system-wide defaults without permission.

## Logs and diagnosis

Capture output when needed:

```sh
set -o pipefail
makepkg --syncdeps 2>&1 | tee build.log
```

Use `set -o pipefail` so a failing makepkg process is not hidden by tee. Preserve the first error and enough context to reproduce the issue.

For a failed stage, inspect:

- The exact command and working directory.
- Whether the dependency belongs in depends, makedepends, or checkdepends.
- Whether source files are stale or incomplete.
- Whether a build directory was reused unexpectedly.
- Whether the build relies on network access during compilation.
- Whether the upstream build system changed.

## Output and cleanup

Inspect generated packages before installation. Do not install a package merely because makepkg completed. Confirm the package name/version, architecture, dependency metadata, and archive contents first.

Avoid deleting the entire source cache or package cache as a generic fix. Remove only the specific stale build output when its contents are understood. See [aur-troubleshooting](../aur-troubleshooting/SKILL.md) for targeted recovery.

## Detailed reference

See [clean chroot workflow](references/clean-chroot-workflow.md) for AUR dependency handling, `pkgctl build`, traditional devtools helpers, and what a clean build does and does not prove.

## Primary references

- [makepkg](https://wiki.archlinux.org/title/Makepkg)
- [makepkg(8)](https://man.archlinux.org/man/makepkg.8)
- [makepkg.conf(5)](https://man.archlinux.org/man/makepkg.conf.5)
- [devtools](https://gitlab.archlinux.org/archlinux/devtools)
