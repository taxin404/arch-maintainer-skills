---
name: aur-troubleshooting
description: "Diagnoses Arch Linux packaging and system package-management failures, including makepkg stages, dependencies, source verification, Git/VCS retrieval, AUR helper errors, pacman locks, and package conflicts. Use when a build or package operation fails."
---

# Packaging and package-manager troubleshooting

Troubleshoot from evidence. Identify the failing layer and first meaningful error before changing configuration or deleting state.

## Triage sequence

1. Capture the exact command, full output, package version, and relevant tool versions.
2. Identify the failing phase: source download, signature/checksum, extraction, dependency resolution, prepare, build, check, package, .SRCINFO, AUR Git push, helper, pacman transaction, or runtime.
3. Find the first error, not only the final "failed" message.
4. Inspect the PKGBUILD and referenced files before retrying arbitrary code.
5. Make one targeted change, rerun the smallest useful check, then repeat the full validation/build.

Do not hide an error with `|| true`, pipe output without `set -o pipefail`, or change multiple unrelated settings at once.

## Source and integrity failures

- Check the exact URL and response status.
- Verify whether upstream moved or replaced the release asset.
- Compare the computed checksum with upstream-published integrity data.
- Check whether the signing key fingerprint matches an independently trusted source.
- Confirm the source filename and source array/checksum array ordering.

Never use `--skipchecksums`, `--skippgpcheck`, or `SKIP` as a blanket fix. If upstream changed the artifact, update the source and verification data only after confirming the new release.

## Dependency failures

Classify the missing tool/library:

- Build-time tool or header: makedepends.
- Runtime shared library or program: depends.
- Test-only framework: checkdepends.
- Optional feature: optdepends.

Check the actual package name in the official repository database. Do not guess package names from upstream library names. Rebuild in a clean environment to find hidden undeclared dependencies.

For ELF dependencies, inspect with `readelf -d`. Investigate plugins and runtime-loaded components separately.

## Build failures

- Confirm the build command matches current upstream instructions.
- Inspect working-directory changes in each function.
- Check for missing submodules, generated files, environment assumptions, and changed compiler versions.
- Clean only stale build output after confirming it is safe to remove.
- Verify that network access is not unexpectedly required during package().
- Run the smallest failing upstream build/test command in the makepkg environment.

Do not add arbitrary compiler flags or disable tests without explaining the reason and documenting a reproducible upstream limitation.

## .SRCINFO and AUR push failures

- After reviewing the PKGBUILD and its referenced files, regenerate with `makepkg --printsrcinfo > .SRCINFO`; this command evaluates the PKGBUILD and must not be used as a safe inspection method for unreviewed code.
- Compare .SRCINFO and PKGBUILD changes.
- Ensure required local source files are committed.
- Confirm the Git remote points at the intended AUR package.
- Check SSH authentication and the expected AUR branch.
- Do not force-push or amend published history unless the maintainer explicitly requests it and understands the impact.

## Pacman database lock

1. Determine whether pacman or an AUR helper is still running.
2. Wait for an active transaction to finish.
3. If the process crashed, inspect process state and logs.
4. Remove the lock only when no package-manager process is using it and the lock is confirmed stale.

Do not instruct users to remove db.lck blindly.

## Signature and keyring failures

- Check the system clock and network connectivity.
- Confirm the keyring package is installed and current.
- Use the normal keyring update path.
- Verify the exact package/source signing key.
- Never globally set `SigLevel = Never` as a troubleshooting shortcut.

## Runtime and installation failures

- Verify the package actually installed and its files match the archive.
- Inspect systemd unit status and journal output when relevant.
- Check required shared libraries and configuration paths.
- Distinguish application bugs from packaging omissions.
- Test removal and reinstall in a disposable environment before suggesting system-wide cleanup.

## Pacman partial-upgrade warnings

If the user previously ran `pacman -Sy` without a full upgrade, explain the partial-upgrade risk. Recommend a supported full system upgrade after reviewing current Arch news and handling any required manual intervention. Do not blindly install arbitrary dependency versions to patch the partial-upgrade state.

## What to request from the user

Ask for the smallest set of evidence that will isolate the problem, typically:

- Exact command and complete error output.
- PKGBUILD and .install file if the issue is package-specific.
- `makepkg --version`, `pacman --version`, and helper version as applicable.
- Whether the build is clean-chroot or host-based.

Never ask for private keys, passwords, or authentication tokens.

## Related skills

- [aur-build](../aur-build/SKILL.md)
- [aur-quality](../aur-quality/SKILL.md)
- [arch-pacman](../arch-pacman/SKILL.md)
- [aur-helpers](../aur-helpers/SKILL.md)
