---
name: aur-vcs
description: "Creates and maintains Arch Linux development packages that track Git, Subversion, Mercurial, Bazaar, Fossil, and other VCS sources, including native makepkg selectors, manual prepare() checkouts, pkgver(), submodules, and update policy. Use for -git and other VCS-tracking PKGBUILDs."
---

# VCS packages

VCS packages track a moving upstream revision. Use them for development snapshots, not as a substitute for a normal stable-release package.

Current makepkg natively supports Git, Subversion, Mercurial, Bazaar, and Fossil VCS sources. Other systems, such as CVS or Darcs, are not native VCS source types in PKGBUILD(5); their repositories must be retrieved manually in prepare() with an explicitly reviewed, reproducible process. Do not invent source protocols such as darcs+https:// or cvs+https:// and assume makepkg understands them.

## Naming and metadata

Use a suffix that identifies the VCS source when appropriate, such as `-git`, `-svn`, `-hg`, `-bzr`, `-fossil`, `-cvs`, or `-darcs`. The VCS guideline recommends a `RELEASE.rREVISION` version shape when a release/revision model exists, or `rREVISION` when upstream has no public release or tags. The pacman package also ships `/usr/share/pacman/PKGBUILD-vcs.proto`. Confirm source handling with the installed makepkg version.

Use `provides` and `conflicts` only when the development package is intended to satisfy or replace the stable package. A versioned provides value may be needed when consumers require versioned dependency satisfaction.

## Git source selectors

Use URL fragments (not query strings) for Git branch, tag, and commit selection:

```bash
# Choose exactly one selector for a moving/development checkout:
source=("$pkgname::git+https://github.com/example/project.git#branch=main")
sha256sums=('SKIP')

# Or select a tag:
# source=("$pkgname::git+https://github.com/example/project.git#tag=v1.2.3")
# Prefer the deterministic-export checksum when supported by makepkg:
# sha256sums=('REPLACE_WITH_VERIFIED_SOURCE_EXPORT_SHA256')

# Or pin a specific commit:
# source=("$pkgname::git+https://github.com/example/project.git#commit=0123456789abcdef")
# Prefer the deterministic-export checksum when supported by makepkg:
# sha256sums=('REPLACE_WITH_VERIFIED_SOURCE_EXPORT_SHA256')
```

- A branch selector follows moving development.
- A tag selector follows a named tag and is not the same as a branch.
- A commit selector pins a specific revision.
- Moving VCS checkouts commonly use `SKIP` because the checkout changes over time; explain why if asked. For immutable/pinned Git sources, makepkg supports deterministic export/checksum use in suitable cases; verify the current PKGBUILD(5) behavior before choosing `SKIP` automatically.
- Git also supports the `?signed` query for checking signed revisions; use it only when the upstream signing model and trusted keys are understood.
- Verify any signed revision/key details against upstream.

## pkgver()

makepkg calls `pkgver()` after fetching the source. The function must emit a version valid for pacman comparison: no hyphens, no whitespace, and no arbitrary text.

Example for a Git repository with usable version tags:

```bash
pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}
```

Check the output with real upstream history. Repositories without tags need a different strategy, for example a commit-count/hash form:

```bash
pkgver() {
  cd "$srcdir/$pkgname"
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}
```

Do not assume every project tags releases with a leading v or uses semantic versioning. Do not include dates or git descriptions without checking that they remain valid and monotonic under pacman version comparison.

## Submodules

Choose one clear strategy and verify it works with the installed makepkg:

- Add required submodule repositories explicitly to the source array and initialize/update them in prepare().
- Or use a documented, reviewed method to bring submodules into the source tree.

Do not assume network access is available during package(). If makepkg's local clone transport blocks submodule updates, inspect the Git version and use a narrowly scoped `git -c protocol.file.allow=always submodule update --init --recursive` only where required and only for trusted local source checkout behavior.

## Large repositories

makepkg's VCS handling does not provide a general supported shallow-clone switch. Do not advertise `#depth=1` as a portable solution. If the repository is too large, investigate upstream release archives, a smaller source component, or an alternate supported packaging approach.

## Update and commit policy

- Build the current checkout and ensure pkgver() emits the expected value.
- Keep source selectors and version generation consistent.
- If the recipe changed but pkgver did not, increment pkgrel. Do not increment pkgrel merely because a moving upstream branch received new commits.
- Regenerate .SRCINFO whenever PKGBUILD metadata changes.
- Do not commit merely because pkgver() would now print a newer value after new upstream commits.
- Commit only meaningful recipe or metadata changes, such as changed dependencies, build logic, patches, or source configuration.
- Do not mark a VCS package out of date solely because upstream has newer commits.

## Verification

Review the PKGBUILD and all referenced files before running makepkg commands. These commands parse/evaluate PKGBUILD content; they are validation/build operations, not safe metadata inspection for untrusted recipes.

```sh
makepkg --verifysource
makepkg --nobuild
makepkg --printsrcinfo > .SRCINFO
```

`makepkg --nobuild` still runs `prepare()`; it is not a metadata-only or side-effect-free inspection command. Review that function and all referenced files first. These commands evaluate the reviewed PKGBUILD. `makepkg --syncdeps` is intentionally omitted because it can install missing dependencies on the host via pacman; use the approval-gated workflow in aur-build or prefer a clean chroot. Generate `.SRCINFO` only after reviewing the recipe and all referenced files.

Inspect the cloned revision and output of pkgver(). If pkgver() fails because tags or history are unavailable, fix the source checkout/version logic rather than hard-coding a guessed version.

## Detailed reference

See [VCS versioning and maintenance](references/versioning-and-maintenance.md) for version monotonicity, source integrity, commit policy, and AUR update semantics.

## Related skills

- [aur-pkgbuild](../aur-pkgbuild/SKILL.md)
- [aur-build](../aur-build/SKILL.md)
- [aur-quality](../aur-quality/SKILL.md)
- [aur-maintenance](../aur-maintenance/SKILL.md)
