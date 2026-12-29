---
name: aur-source-research
description: "Researches upstream software releases and packaging inputs for Arch Linux: canonical source URLs, release tags, checksums, signatures, licenses, dependencies, and architecture support. Use before writing or updating a PKGBUILD when upstream facts must be established."
---

# Upstream source research

Research and record the facts a maintainer needs before writing a PKGBUILD. Do not turn guesses into package metadata.

## 1. Identify the authoritative upstream

1. Start from the project website, official source repository, or documentation linked by the project.
2. Confirm the repository belongs to the intended project and is not an unofficial fork.
3. Identify the current stable release and its publication date. Distinguish release date from the date a page was updated or indexed.
4. For release assets, prefer the upstream source archive over automatically generated archives when the project provides a canonical release tarball.
5. Record the exact version, tag, commit, URL, and retrieval date used for the package.
6. Check whether the project is already packaged in the official repositories and AUR before proposing a new package.

Do not use a random mirror, CDN URL, package search result, or third-party repackaging site as the authoritative source without a clear reason. For proprietary or access-restricted software, read the current Nonfree applications package guidelines and confirm whether the download URL may legally be redistributed or linked. Some non-redistributable sources must be referenced by filename only so the user obtains the file separately; never mirror restricted assets without permission.

## 2. Choose the package model

| Upstream distribution | Likely package model |
|---|---|
| Versioned source archive | Regular source package |
| Git branch tracking development | VCS package, commonly with a -git suffix |
| Upstream binary release only | Evaluate a prebuilt package model, inspect licensing and redistribution terms, and apply the current AUR/nonfree naming rules. A -bin suffix is commonly used for prebuilt alternatives when source is available, but the Arch nonfree guideline says not to use -bin when the proprietary source is unavailable. |
| AppImage or vendor installer | Prefer extracting and integrating files only when licensing and layout permit; do not run vendor installers during package() |
| Python/Node/Rust/Go source | Use the language ecosystem's reproducible/offline-friendly packaging conventions; see aur-pkgbuild |

Do not create a VCS package when upstream provides normal stable releases and the user wants stable software.

## 3. Verify source integrity

Prefer, in order:

1. A detached OpenPGP signature with a fingerprint independently published by upstream.
2. A checksum published over an authenticated upstream channel.
3. A checksum calculated from the exact official download, with the source URL and retrieval method documented.
4. If no trustworthy verification mechanism exists, explain the limitation and use the strongest practical available integrity check.

Important distinctions:

- A checksum downloaded from the same compromised location as the archive does not independently authenticate the source.
- Never invent or reuse a checksum from a different version.
- Never replace a real checksum with `SKIP` merely to make a build pass.
- VCS sources normally use `SKIP` because the fetched checkout changes; pin a branch, tag, or commit when the packaging goal requires it.
- Put upstream-published signing keys in `validpgpkeys` only after verifying their full fingerprints through an independent trusted channel.

After an existing PKGBUILD and its referenced files have been reviewed, generate candidate checksum fields with:

```sh
makepkg -g
```

`makepkg -g` evaluates the PKGBUILD and fetches its declared sources, so it is not a safe way to inspect an unreviewed recipe. Then compare generated values with upstream-published values where available; a locally generated checksum proves byte identity for that download, not publisher authenticity.

## 4. Inspect licensing and redistribution

- Identify the license of the upstream software from the repository/release, not from a package listing alone.
- Check whether source redistribution, binary redistribution, bundled assets, fonts, and vendored dependencies have separate terms.
- Distinguish the PKGBUILD/package-source license from the upstream software's `license=()` metadata.
- Do not label upstream software as 0BSD just because 0BSD is convenient for licensing packaging files.
- If license terms are unclear or prohibit redistribution, stop and report the issue instead of assuming permission.

## 5. Discover dependencies

Start with upstream build documentation and build-system manifests:

- C/C++: CMake, Meson, Autotools, pkg-config files, linker metadata.
- Python: pyproject.toml, setup.cfg/setup.py, import/runtime requirements.
- Node.js: package.json, lockfiles, bundling and runtime behavior.
- Rust: Cargo.toml, Cargo.lock, feature flags and vendored dependencies.
- Go: go.mod, go.sum, module download behavior, vendored source.
- Java: Gradle/Maven manifests and runtime requirements.

Classify each dependency:

- `depends`: required to run the installed package.
- `makedepends`: required only to build.
- `checkdepends`: required only to run tests.
- `optdepends`: optional runtime features, with a concise explanation.

Do not list tools already provided by `base-devel` as package-specific makedepends unless the package needs a version or feature not provided by the base-devel toolchain. Do not infer dependencies from imported names alone; verify the actual runtime/build path. Declare every direct runtime dependency even if another dependency currently pulls it in transitively; transitive dependencies can change.

For compiled binaries, inspect ELF metadata with tools such as `readelf -d` and `readelf -l`. Treat unknown binaries as untrusted; do not execute them just to discover dependencies.

## 6. Confirm architecture support

- AUR submissions must support x86_64.
- Use `arch=('any')` only when the installed files are architecture-independent.
- Otherwise use `arch=('x86_64')` and confirm upstream actually supports that architecture.
- Do not claim a package is architecture-independent if it includes ELF binaries, architecture-specific native extensions, or generated machine code.

## 7. Research output

Before PKGBUILD authoring, produce a concise source dossier:

| Fact | Evidence |
|---|---|
| Upstream project | Canonical URL |
| Version/tag/commit | Exact value and release URL |
| Source URL | Exact downloadable URL |
| Integrity | Checksum/signature and where it came from |
| License | Upstream license and any redistribution caveat |
| Architecture | x86_64, any, or not suitable |
| Dependencies | depends/makedepends/checkdepends/optdepends with rationale |
| Packaging model | source, VCS, or binary and why |

Mark unavailable information as unknown. Never fill a gap with a plausible-looking value.

## Primary references

- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [makepkg](https://wiki.archlinux.org/title/Makepkg)
