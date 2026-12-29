---
name: aur-pkgbuild
description: "Creates, explains, and refactors Arch Linux PKGBUILD files, including metadata, dependencies, sources, integrity checks, package functions, split packages, and language-specific build patterns. Use when authoring or changing a PKGBUILD."
---

# PKGBUILD authoring

A PKGBUILD is executable Bash input to makepkg. Design it as a small, auditable recipe that downloads verified source, builds without privileged side effects, and stages files under the package root.

## Before editing

1. Inspect the upstream build system and project tree.
2. Use [aur-source-research](../aur-source-research/SKILL.md) to establish version, source URL, license, dependencies, architecture, and integrity data.
3. Read an existing PKGBUILD and preserve intentional local conventions unless they are incorrect.
4. Check the current `PKGBUILD(5)` and `makepkg(8)` man pages when a field or function is uncertain.

For detailed CMake, Meson, Python, Go, Rust, Node.js, and Java patterns, consult [the build-system reference](references/build-systems.md). For Electron, modern .NET versus Mono, DKMS, precompiled kernel modules, fonts, web applications, proprietary software, and security-sensitive packages, consult [the specialized package decision guide](references/specialized-packages.md) and the matching current Arch guideline.

Never invent a checksum, PGP fingerprint, dependency, URL, or version. Never execute a PKGBUILD as root.

## Canonical structure

Use the conventional order below; omit fields that do not apply.

```bash
# Maintainer: Name <name at example dot org>
pkgname=example
pkgver=1.2.3
pkgrel=1
pkgdesc='Short package description'
arch=('x86_64')
url='https://example.org/project'
license=('MIT')
depends=('runtime-dependency')
makedepends=('build-tool')
checkdepends=('test-tool')
optdepends=('optional-tool: enables optional feature')
source=("$pkgname-$pkgver.tar.gz::https://example.org/releases/$pkgname-$pkgver.tar.gz")
sha256sums=('REPLACE_WITH_VERIFIED_CHECKSUM')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  ./configure --prefix=/usr
  make
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  make check
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
```

The checksum above is a placeholder, not a valid value. Replace it with a checksum verified for the exact source archive before building.

## Metadata fields

- `pkgname`: lowercase package identifier. Follow Arch naming rules and use a suffix such as `-git` for development snapshots when appropriate.
- `pkgver`: upstream version in a makepkg-compatible form. It must not contain a hyphen; convert upstream separators as necessary without losing ordering.
- `pkgrel`: start at 1 for a new upstream version. Increment for packaging-only changes when the package version is unchanged. Reset to 1 for a new upstream version.
- `epoch`: use only when version comparison cannot otherwise order a package correctly.
- `pkgdesc`: concise description; avoid repeating the package name.
- `arch`: use `any` only for architecture-independent content; otherwise list supported architectures. AUR packages must support x86_64.
- `url`: authoritative upstream project URL.
- `license`: upstream software license identifier(s), not the license chosen for this repository's PKGBUILD.
- `groups`, `backup`, `options`, `install`, `provides`, `conflicts`, `replaces`: include only when needed and justify non-obvious choices.

## Dependencies and package relations

- `depends`: runtime requirements not guaranteed by the base system.
- `makedepends`: build-time requirements.
- `checkdepends`: test-only requirements.
- `optdepends`: optional runtime integrations, each with a useful explanation.
- `provides`: virtual or alternate package name; add a version only when consumers need versioned dependency satisfaction.
- `conflicts`: packages that cannot be installed alongside this package.
- `replaces`: reserve for package renames, not as a generic substitute for conflicts.

Do not list every build tool as a runtime dependency. Do not redundantly list packages supplied by base-devel. List every direct first-level runtime dependency even if it is currently pulled in transitively by another dependency. Verify dependency names against the official package database and inspect the resulting package with namcap.

## Sources and integrity

- Use HTTPS where upstream supports it.
- Name ambiguous download files with `name::URL` to avoid collisions in SRCDEST.
- Keep parallel arrays aligned: each source needs a corresponding checksum entry.
- Use `sha256sums`, `sha512sums`, or BLAKE2 checksums as appropriate; prefer upstream-published verification data.
- Use `validpgpkeys` only with verified full fingerprints.
- Use `SKIP` only when justified, such as mutable VCS checkouts or a source whose integrity is verified through another explicit mechanism.
- Use URL fragments for VCS selectors, for example `#branch=main`, `#tag=v1.2.3`, or `#commit=abcdef...`.

After reviewing the PKGBUILD and its referenced files, generate and review checksum candidates with `makepkg -g` or `updpkgsums`. These tools evaluate PKGBUILD content and fetch sources; never use them to inspect an unreviewed recipe or blindly trust the resulting checksum.

## Build functions

- `prepare()`: apply patches, configure submodules, or perform source-tree preparation.
- `build()`: compile or build artifacts. Do not install files into the live system.
- `check()`: run the upstream test suite when meaningful. If tests cannot run, document why rather than silently pretending they passed.
- `package()`: stage the final filesystem under `$pkgdir`. Do not use sudo, write outside the package root, start services, or make network requests.

Use `"$srcdir"` and `"$pkgdir"` consistently. Quote variable expansions and paths. Prefer upstream build-system install targets over manually copying large trees.

### Common build systems

- Autotools: `./configure --prefix=/usr`, `make`, then `make DESTDIR="$pkgdir" install`.
- CMake: configure with `-DCMAKE_INSTALL_PREFIX=/usr`; build separately; use `DESTDIR="$pkgdir" cmake --install build`.
- Meson: `meson setup build --prefix=/usr`; `meson compile -C build`; `DESTDIR="$pkgdir" meson install -C build`.
- Python: prefer PEP 517 with `python-build` and `python-installer`; install the wheel into `$pkgdir` with the correct prefix. Match the backend and dependencies to the upstream pyproject.toml.
- Node.js: prefer upstream-supported offline/bundled workflows. Never allow a package() function to download packages or reach the network.
- Rust: use `cargo fetch --locked` during source preparation where supported, then build with `--offline --frozen`; make sure all crates are available in the source cache or vendored tree.
- Go: use module vendoring or an explicit module cache prepared before the build; do not access the network from package().

These are patterns, not copy-paste recipes. Confirm upstream paths, options, build directories, and install targets.

## Split packages

Use `pkgbase` and an array-valued `pkgname` only when multiple outputs are built from the same source tree. Each `package_<name>()` function must install only the files belonging to that output. Define shared dependencies at the base level and package-specific dependencies with the appropriate split-package syntax. Regenerate .SRCINFO and inspect every produced archive.

## Install scripts

A `.install` file is executed on the target system during package transactions. It is not a build-time script or a sandbox. Keep hooks minimal and idempotent. Never use it to download software, overwrite user data, create users without a clear need, or enable/start services automatically.

## Standard filesystem layout

- Binaries: `/usr/bin`
- Libraries: `/usr/lib`
- Architecture-independent data: `/usr/share`
- Documentation: `/usr/share/doc/$pkgname`
- Configuration: `/etc` only for genuine system-wide defaults
- User data/configuration: let the application follow XDG conventions

Do not install files under `/usr/local`, `/opt` without a specific reason, or arbitrary top-level directories. Avoid bundled duplicate shared libraries when the system library is appropriate.

## Before handing off

1. Run `bash -n PKGBUILD`.
2. Run ShellCheck with packaging-aware exclusions where needed; explain each suppression.
3. After reviewing the PKGBUILD and its referenced files, run `makepkg --printsrcinfo > .SRCINFO`. This command evaluates the PKGBUILD; it is not a safe inspection tool for unreviewed code.
4. Build as a normal user.
5. Inspect the package with `namcap` and archive listing tools.
6. Follow [aur-package-standards](../aur-package-standards/SKILL.md) and [aur-quality](../aur-quality/SKILL.md). Consult [references/build-systems.md](references/build-systems.md) for language/framework patterns and [references/specialized-packages.md](references/specialized-packages.md) for Electron, .NET, DKMS, kernel modules, fonts, web apps, and proprietary packages.

## Primary references

- [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [PKGBUILD(5)](https://man.archlinux.org/man/PKGBUILD.5)
