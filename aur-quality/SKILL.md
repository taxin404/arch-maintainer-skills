---
name: aur-quality
description: "Reviews and validates Arch PKGBUILDs and built package archives for correctness, security, dependencies, filesystem layout, and policy compliance. Use before AUR submission, after recipe changes, or when a package needs a thorough audit."
---

# PKGBUILD and package quality assurance

A successful build does not prove a package is correct or safe. Review the recipe before execution, then validate the generated archive and test behavior in a disposable environment.

## 1. Review before running

Read the entire PKGBUILD and every referenced local file, including .install scripts, patches, desktop files, and helper scripts.

Look for:

- Commands with side effects outside the build directory.
- Network access inside package(), unexpected downloads, or self-updating installers.
- `sudo`, root checks, user/group creation, service activation, or host configuration changes.
- Unpinned or unexpected sources and weak integrity handling.
- Shell constructs that expand untrusted input or write outside `$srcdir`/`$pkgdir`.
- Vendored libraries, bundled binaries, license conflicts, and unnecessary permissions.
- Commands that disable signature/checksum verification or suppress failures.

Do not execute a suspicious PKGBUILD merely to see what happens.

## 2. Static checks

If ShellCheck or namcap is missing, ask before installing audit tools because package installation changes the system. Prefer the official repositories; do not install an AUR helper or execute an unreviewed AUR recipe just to obtain an audit tool. Then run:

```sh
bash -n PKGBUILD
shellcheck --shell=bash --exclude=SC2034,SC2154,SC2164 PKGBUILD
namcap PKGBUILD
```

The ShellCheck exclusions are common for PKGBUILD metadata and makepkg-provided variables; do not suppress unrelated warnings globally. Prefer inline, narrow suppressions with an explanation if a warning is genuinely unavoidable.

Namcap uses:
- `E:` for errors that should be fixed.
- `W:` for warnings that need investigation.
- `I:` for optional information.

Do not add `|| true` to CI just to make the audit step green. Investigate the output and document any justified exception.

## 3. Build and inspect

Build as an unprivileged user, preferably in a clean chroot. After the build, perform a safe first inspection of the archive before running dependency-analysis tools:

```sh
# List archive paths without extracting anything
bsdtar -tf ./package.pkg.tar.zst

# Read package metadata
pacman -Qip ./package.pkg.tar.zst
```

Then extract the reviewed archive into a new temporary directory as an unprivileged user, following the safe extraction procedure in the [audit playbook](references/audit-playbook.md). Review file types, permissions, symlinks, and ELF program interpreters (with `readelf -l`) before running `namcap` on the archive. Repeat the inspection for each archive produced by a split package.

**Important:** namcap's `depends` rule invokes `ldd` on executables. Arch warns that `ldd` can execute code for unusual ELF interpreters. Do not run the full archive analysis on an unknown or adversarial archive before static inspection. For an initial pass, use `namcap -e depends ./package.pkg.tar.zst` to exclude that rule; run full dependency analysis only after the executable contents have been reviewed or inside an isolated disposable environment.

Check for:

- Expected files only; no source tree, build cache, or temporary artifacts.
- Correct executable/library/data paths.
- No world-writable files or unexpected SUID/SGID bits.
- Correct ownership metadata and file modes.
- No accidental files under /home, /root, /tmp, or arbitrary root paths.
- Correct package architecture and dependency metadata.
- Correct licenses and packaged license files.

Use read-only inspection first. Do not extract an untrusted package archive over the host filesystem.

## 4. Dependency validation

- Compare PKGBUILD dependencies with build-system manifests and actual runtime needs.
- Inspect ELF metadata with `readelf -d` and `readelf -l`.
- Use namcap as a source of hints, not as proof of completeness.
- Review dynamically loaded plugins and optional features that static ELF metadata cannot reveal.
- Test the package in a clean environment so undeclared host dependencies are not masked.

Do not run untrusted binaries as root. Avoid using `ldd` on unknown executables; use static inspection tools first.

## 5. Functional tests

Where appropriate, test in a disposable Arch VM or container:

1. Install the generated package.
2. Run the primary executable and basic health check.
3. Verify expected desktop files, icons, MIME entries, services, or libraries.
4. Check logs and runtime errors.
5. Remove the package and confirm user data is not unexpectedly deleted.
6. Test upgrade behavior when configuration files or service units are involved.

A service package should install its unit but should not automatically start or enable it during installation.

## 6. Source, licensing, and supply-chain checks

- Verify source checksums for the exact version being built.
- Verify upstream signatures when available and validate key fingerprints independently.
- Check AUR packaging-source licensing separately from the packaged software's license field. For Arch 0BSD/REUSE policy alignment, run `pkgctl license check` and review REUSE annotations for third-party content.
- Inspect submodules, vendored dependencies, GitHub release attachments, and binary blobs.
- Confirm package build steps do not silently fetch changing dependencies.
- Avoid mutable upstream URLs for release packages where versioned URLs are available.

## 7. .SRCINFO consistency

After reviewing the PKGBUILD and every referenced file, regenerate metadata after changing PKGBUILD metadata:

```sh
makepkg --printsrcinfo > .SRCINFO
git diff -- PKGBUILD .SRCINFO
```

`makepkg --printsrcinfo` evaluates the PKGBUILD. Never use it as a safe way to inspect an unreviewed recipe. The .SRCINFO diff should reflect the intended metadata changes. A stale .SRCINFO makes AUR metadata inconsistent with the PKGBUILD.

## 8. Reproducibility

Prefer deterministic upstream build modes and stable source inputs. Do not set `SOURCE_DATE_EPOCH` to the current time inside the PKGBUILD; it must be derived from stable source metadata when applicable. Use current Arch tooling such as `makerepropkg` or the `repro` utility when appropriate, and document known non-reproducible inputs.

## CI guidance

CI should fail when required checks fail. A minimal lint job can run bash -n, ShellCheck, metadata validation, and namcap. A full package build belongs in a controlled Arch environment with explicit dependency setup; do not pretend an Ubuntu-only metadata job verifies an Arch package build.

### Remote build evidence

A remote build is valid evidence only for the exact source commit, target architecture, and environment recorded by that run. Verify the run URL/ID, branch and commit SHA, build log, tool/package versions, and artifact origin before auditing its output. Never use artifacts from a previous or unrelated run.

Distinguish an Arch container build from a devtools clean-chroot build. A container can provide an isolated Arch userspace, but it does not prove that the build used a clean chroot. Review package archives after downloading them: inspect metadata, paths, permissions, symlinks, and dependencies. Do not automatically infer functional correctness, runtime success, security, or reproducibility from a successful CI job.

Do not place AUR SSH keys, GPG private keys, signing credentials, or other publication secrets in the builder. A successful remote build must not trigger an automatic AUR push or repository release. See [low-resource and remote package builds](../aur-build/references/low-resource-remote-builds.md).

## Detailed audit reference

Use [the audit playbook](references/audit-playbook.md) for staged static review, archive inspection, safe dependency analysis, functional transaction testing, licensing checks, and a structured finding format.

## Validation levels and approval language

Never collapse source verification, static review, building, archive inspection, and runtime testing into one "passed" result. State the highest level actually completed.

| Level | Evidence required | Permitted status wording |
|---|---|---|
| Source verification | Exact source URLs and integrity checks completed | "Sources verified"; package build not tested |
| Static review | PKGBUILD and referenced files reviewed; syntax/lint checks reported | "PKGBUILD review passed" or "approved for a build"; package not yet built |
| Build | makepkg completed successfully in the stated environment | "Build passed"; runtime behavior not yet proven |
| Archive audit | Built archive metadata, paths, permissions, and namcap findings inspected | "Package archive audit passed"; installation/runtime not yet proven |
| Functional test | Installation, primary behavior, upgrade/removal as relevant tested in a disposable environment | "Functional tests passed" with exact scope |

Use "approved" only with a qualifier that identifies what was approved. A read-only review may approve a recipe for the next build stage, but must not imply that a package was built, installed, or proven to work. If a check could not run because a tool or environment was unavailable, mark it "not run" rather than passing it by inference.

For every final report, separate:
- Confirmed defects.
- Warnings or risks that need judgment.
- Recommendations that are not blockers.
- Checks completed and checks not run.
- The next safest action.

## Audit report

Report each finding with severity, evidence, impact, and a suggested correction. Separate definite defects from warnings and questions. Never claim a package is secure or fully validated based solely on namcap or a successful makepkg run.

## Primary references

- [namcap](https://wiki.archlinux.org/title/Namcap)
- [namcap(1)](https://man.archlinux.org/man/namcap.1)
- [ldd(1)](https://man.archlinux.org/man/ldd.1)
- [Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [Package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [Reproducible builds](https://reproducible-builds.org/)
