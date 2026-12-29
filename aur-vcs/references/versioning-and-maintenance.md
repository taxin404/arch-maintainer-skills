# VCS source, pkgver, and maintenance reference

## Naming

When a package tracks a moving development branch rather than a fixed release, append the VCS suffix to pkgname (for example -git, -svn, -hg, -bzr, -fossil, -cvs, or -darcs). If the source is pinned to a specific release/tag, follow the stable package naming rules instead.

The installed pacman package provides a VCS PKGBUILD prototype at /usr/share/pacman/PKGBUILD-vcs.proto. Inspect it as a starting point, not as a substitute for current documentation.

## Native and manual VCS retrieval

Current makepkg natively supports Bazaar, Git, Subversion, Fossil, and Mercurial source handlers. The selectors are VCS-specific: Bazaar uses revision; Fossil uses branch/commit/tag; Git uses branch/commit/tag; Mercurial uses branch/revision/tag; Subversion uses revision. Other systems such as CVS and Darcs require explicit manual retrieval in prepare(); they are not native makepkg VCS source handlers. For manual retrieval, declare the client in makedepends, pin a revision/tag/commit or other immutable source state, document how it is verified, and avoid undeclared downloads in build() or package().

## Version shape

Arch's VCS guideline recommends a version form such as RELEASE.rREVISION, where REVISION monotonically identifies the source tree. If upstream has no public release or tags, a revision-only form such as rREVISION can be used.

A version function must output a makepkg-compatible pkgver: no hyphens, whitespace, or arbitrary annotations. Confirm real values with vercmp; do not assume that a Git describe string is always ordered correctly.

Example, only when tags and history are meaningful:

~~~
pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}
~~~

For a repository without tags:

~~~
pkgver() {
  cd "$srcdir/$pkgname"
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}
~~~

If PKGBUILD changes (dependencies, source URL, build recipe) but the resulting pkgver did not change, increment pkgrel. If the source revision changed and pkgver changes, do not needlessly increment pkgrel as well.

## Selectors and integrity

- branch= tracks a moving branch.
- tag= tracks a tag name; upstream may move tags, so verify the project's tagging practices.
- commit= pins a particular commit.
- Use URL fragments (#branch=main, #tag=vX, #commit=...) rather than query-string selectors.
- Moving VCS checkouts commonly use SKIP because content changes; do not use SKIP for fixed release archives to bypass a checksum mismatch. Current PKGBUILD(5) notes that some VCS sources, especially Git, support checksum pinning through deterministic export; inspect the installed makepkg implementation and prefer a content checksum when the source is immutable and the behavior is supported.
- Use the required VCS client in makedepends.
- Verify submodules and nested source trees. Make their inputs explicit and ensure prepare() does not rely on untrusted remote changes.

## Build and offline behavior

makepkg VCS source handling does not expose a portable general-purpose shallow clone option. Do not advertise #depth=1 as a universal solution. For large upstream repositories, investigate an official release source archive or a smaller source component.

Cargo, Go, npm, and Meson subproject dependency managers have their own caches/locking behavior. Use each ecosystem's Arch-specific packaging guideline to fetch dependencies in a controlled preparation stage and keep subsequent build stages reproducible.

## Commit policy

The AUR guideline explicitly says not to commit mere pkgver bumps for VCS packages. New upstream commits alone do not mean the package is out of date and should not produce a maintainer commit. Commit when the PKGBUILD or supporting files actually change, such as dependencies, source selectors, patches, or build logic. Regenerate .SRCINFO for metadata changes.

## References

- [VCS package guidelines](https://wiki.archlinux.org/title/VCS_package_guidelines)
- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [PKGBUILD(5)](https://man.archlinux.org/man/PKGBUILD.5)
