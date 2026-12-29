# PKGBUILD and package audit playbook

Use this playbook after reviewing the complete PKGBUILD and all local files, then after building a candidate package in a clean environment. Tool output is evidence, not proof.

## Phase 1: Static review before execution

Read the PKGBUILD and every referenced file: .install scripts, patches, service units, desktop files, wrappers, and local source files.

Look for:
- Network calls or undeclared downloads in package(), unexpected self-updaters, and mutable unpinned sources.
- Writes outside $srcdir/$pkgdir, sudo, root checks, chown, user/group creation, automatic service activation, firewall changes, or host configuration edits.
- Checksum/signature bypasses, curl | sh, hidden binaries, obfuscated shell, and ignored command failures.
- Unquoted variables, unsafe globs, hard-coded home paths, and use of makepkg's internal helper functions.
- Bundled libraries, unclear license provenance, unnecessary permissions, or build output installed into the final archive.

A PKGBUILD is executable Bash. Do not source or run a suspicious PKGBUILD to inspect its metadata. Even makepkg --printsrcinfo evaluates the recipe, so review it first.

## Phase 2: Syntax and lint

For a reviewed recipe:

~~~
bash -n PKGBUILD
shellcheck --shell=bash --exclude=SC2034,SC2154,SC2164 PKGBUILD
namcap PKGBUILD
~~~

Explain every extra ShellCheck suppression. The common exclusions cover makepkg-provided variables and metadata arrays, not general shell correctness.

namcap reports:
- E: errors that should be fixed unless a specific false positive is proven.
- W: warnings that require investigation.
- I: informational suggestions.

Do not hide findings with || true in CI.

## Phase 3: Build and first-contact archive review

Build as a normal user, preferably in a clean chroot. Before running binary-analysis tools or any binary from the result, inspect the archive and metadata:

~~~
bsdtar -tf ./package.pkg.tar.zst
pacman -Qip ./package.pkg.tar.zst
# Repeat for each archive if the PKGBUILD produces split packages
~~~

Extract only after reviewing the archive listing, into a newly created temporary directory, as an unprivileged user, never over the live root filesystem. bsdtar protects against absolute paths, `..` path components, and symlink traversal by default. Keep those safeguards enabled: never use `-P`/`--absolute-paths` or `-U`/`--unlink` for an untrusted package archive. Use `-k` to keep any existing file rather than overwriting it, and remove only the exact temporary directory created for the audit.

~~~
tmpdir="$(mktemp -d)"
bsdtar -xkf ./package.pkg.tar.zst -C "$tmpdir"
find "$tmpdir" -perm -0002 -ls
find "$tmpdir" -perm /6000 -ls
find "$tmpdir" -type f -exec file {} +
~~~

Review paths, permissions, ownership, symlinks, desktop entries, services, and binaries. For each ELF executable, inspect its program interpreter and headers with `readelf -l` before dependency-analysis tools. Clean up only the exact temporary directory created by the audit.

## Phase 4: Dependency correctness

Only after the first-contact archive review, run `namcap PKGBUILD` and then `namcap ./package.pkg.tar.zst` as appropriate. Namcap provides useful dependency and hierarchy hints, but its `depends` rule invokes `ldd` on executables. Arch warns that `ldd` may execute code for unusual ELF interpreters. For an unknown or adversarial archive, use `namcap -e depends ./package.pkg.tar.zst` during initial analysis or run full dependency analysis in an isolated disposable environment.


- List every direct runtime dependency; do not rely on transitive dependencies.
- Compare PKGBUILD metadata with build manifests, scripts, ELF NEEDED entries, plugins, and runtime-loaded components.
- Use readelf -d/-l for static ELF inspection. Avoid ldd on an untrusted executable because its behavior can execute a program interpreter.
- Inspect shebangs and imports in scripts.
- Review optional features separately and use optdepends when they are not required for general function.
- A clean chroot reveals missing build dependencies but does not prove runtime dependency completeness.

## Phase 5: Licensing and source integrity

- Verify checksums against upstream-published values when available.
- Verify OpenPGP signatures and full key fingerprints independently.
- Distinguish the upstream software license array from the AUR packaging-source license.
- Check LICENSE and/or REUSE.toml; for Arch 0BSD policy alignment use pkgctl license check.
- Review third-party icons, fonts, patches, and vendored files for their actual source licenses.
- Inspect submodules and binary release assets.

## Phase 6: Functional and transaction tests

Use a disposable Arch VM or test chroot where practical:

1. Install the exact package archive and review pacman's transaction.
2. Launch or exercise the primary functionality.
3. Verify desktop integration, MIME types, icons, systemd units, completions, libraries, and expected file ownership.
4. Check logs and runtime errors.
5. Upgrade over an older test package to inspect configuration preservation and .pacnew behavior.
6. Remove the package and confirm user data and unrelated files are preserved.

Do not enable or start services automatically as part of installation. Do not run unknown binaries as root.

## Phase 7: .SRCINFO and reproducibility

After changing metadata:

~~~
makepkg --printsrcinfo > .SRCINFO
git diff --check
git diff -- PKGBUILD .SRCINFO
~~~

For reproducibility, use stable source inputs and the current Arch rebuilder workflow. Compare only under sufficiently controlled inputs and configurations. Do not set SOURCE_DATE_EPOCH to the current wall-clock time inside a PKGBUILD.

## Finding format

| Field | Required information |
|---|---|
| Severity | Critical / High / Medium / Low / Informational |
| Evidence | File, line, command output, or archive path |
| Impact | Concrete build, install, runtime, maintenance, or security consequence |
| Recommendation | Minimal corrective change |
| Confidence | Confirmed / likely / requires reproduction |

Never claim a package is secure or fully validated based only on a clean build, ShellCheck, or namcap.

## References

- [namcap](https://wiki.archlinux.org/title/Namcap)
- [namcap(1)](https://man.archlinux.org/man/namcap.1)
- [ldd(1)](https://man.archlinux.org/man/ldd.1)
- [Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [Clean chroot build](https://wiki.archlinux.org/title/Building_in_a_clean_chroot)
- [Reproducible builds](https://wiki.archlinux.org/title/Reproducible_builds)
