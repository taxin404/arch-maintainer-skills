# Build-system packaging patterns

These are informed starting points, not universal recipes. Inspect upstream build files, follow the matching specialist Arch package guideline, and confirm each command against the installed tool version. Every phase must use declared source inputs and place final files under $pkgdir.

## Shared rules

- Discover the actual build system from its manifests and upstream build documentation.
- Declare build-only tools in makedepends, runtime requirements in depends, and test-only tools in checkdepends.
- Do not list base-devel members redundantly.
- Preserve makepkg's compiler/linker flags. Build systems can override them, so inspect generated build commands.
- Ensure every dependency needed for an offline build is included in the source/cache preparation workflow.
- Do not access the user's home directory, system configuration, or host package files as build inputs.
- Do not download software in package(). Network fetching belongs in source retrieval or a clearly controlled prepare() workflow.
- Run tests only when they are supported and meaningful. If tests are skipped, state why.

## Autotools

~~~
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
~~~

Run autoreconf -fi in prepare() only when generated configure files are missing or patches require regeneration. Declare the actual autotools components. Do not assume make check exists.

## CMake

~~~
build() {
  cmake -B build -S "$pkgname-$pkgver" \
    -D CMAKE_BUILD_TYPE=None \
    -D CMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
~~~

- CMake's default build type is None, but projects may set their own Release flags. Explicitly setting None can avoid unwanted defaults, but inspect the project's CMake files and resulting compile commands. Some projects intentionally set required Release flags.
- Review FetchContent and custom ExternalProject declarations. Make all sources explicit and ensure the build does not download untracked content.
- Choose the generator/build tool deliberately and declare it in makedepends.

## Meson

Preferred Arch-oriented wrapper:

~~~
build() {
  arch-meson build "$pkgname-$pkgver"
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  DESTDIR="$pkgdir" meson install -C build
}
~~~

If using Meson directly, pass --prefix=/usr and normally --buildtype=plain. arch-meson is a wrapper included with Meson that applies Arch-oriented options. Prefer meson setup explicitly over the ambiguous bare meson invocation.

If upstream uses downloadable Meson subprojects, inspect them and fetch all needed content during preparation using a controlled workflow. Do not bundle subprojects that should be provided by system libraries.

## Python (PEP 517)

For a project with pyproject.toml, build a wheel and install it into the package root:

~~~
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-backend-name')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
~~~

Replace python-backend-name with the actual backend package. Inspect build-system.build-backend in pyproject.toml; if not configured, setuptools may be the default. Arch's python-build-backend group can help identify available backends, but depend on the concrete required package.

Use --no-isolation so makepkg-provided build dependencies are used instead of an ad hoc network-populated virtual environment. For projects deriving their version from Git metadata, the upstream source tarball may not include .git. Set the backend-specific version variable only when the backend requires it. Examples:

- setuptools-scm, hatch-vcs, flit-core: SETUPTOOLS_SCM_PRETEND_VERSION
- python-pbr: PBR_VERSION
- python-pdm-backend: PDM_BUILD_SCM_VERSION

Use upstream-provided source tarballs when possible. Python libraries usually use a python- prefix; standalone applications often use their application name. Native extensions make the package architecture-dependent.

## Go

For module-based projects, keep the module cache within the makepkg source tree, pass hardening flags, and ensure the upstream Makefile does not overwrite GOFLAGS:

~~~
prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOPATH="$srcdir"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o "$pkgname" ./cmd/example
}
~~~

Adapt the command path to upstream's actual main package. Projects without Go modules may need a go.mod generated during prepare(), but running go mod init/tidy can resolve changing dependencies and harm reproducibility; prefer fixing that upstream or document the compromise. If vendor/modules.txt exists and is current, -mod=vendor may be appropriate.

## Rust / Cargo

~~~
prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}
~~~

- The target triple in cargo fetch must match the build host/target; the example derives the host triple from the installed rustc. Cross-compilation requires the intended target triple instead.
- Follow upstream's rust-toolchain or rust-toolchain.toml if it specifies a toolchain; do not force stable when nightly is required.
- --locked preserves Cargo.lock; --frozen additionally prevents network access during later cargo commands.
- Use --all-features only if that is the intended package configuration. Feature selection changes dependencies and resulting behavior.
- Cargo fetch should be in prepare() so later phases can run offline.

## Node.js

Arch's Node.js guideline recommends:
- Prefix library packages with nodejs-; standalone applications generally use the application name.
- Prefer a versioned upstream or npm registry tarball source. For an unscoped package, the registry pattern is https://registry.npmjs.org/NAME/-/NAME-VERSION.tgz; use npm view NAME@VERSION dist.tarball for more complex/scoped packages.
- Declare npm in makedepends if it is used.
- Use noextract for an npm tarball when it should be handled directly by npm.
- Keep npm cache under $srcdir rather than polluting a user's home cache.

Inspect package.json scripts, lockfiles, native addons, bundled dependencies, and runtime behavior. npm can fetch transitive dependencies when processing a tarball; make those dependencies and network behavior explicit, keep the build reproducible where possible, and do not let package() unexpectedly resolve mutable dependencies from the network. Use a controlled, lockfile-respecting workflow and verify the output paths after npm's global-prefix install. Do not blindly run third-party lifecycle scripts.

## Java

Java applications need a deliberate classpath and runtime model:

- Review Arch's Java package guideline before packaging.
- Use /usr/share/java/PACKAGE for application JARs and avoid adding global CLASSPATH or PATH entries.
- Move common libraries to their own system packages when practical; do not bundle system libraries unnecessarily.
- A launcher in /usr/bin may change to the application directory before executing Java so relative resources resolve correctly.
- Declare the actual Java runtime requirement.
- Do not install Maven/Gradle caches, wrapper distributions, or development-only files into the package.

## Electron

Read the current Electron package guideline. Prefer the system Electron runtime when the application is compatible with the available version. A prebuilt copy of Electron makes the package architecture-dependent and has a different filesystem layout; native Node extensions are architecture-specific. Do not modify package.json/package-lock.json versions with blind sed substitutions.

## Fonts, DKMS, kernel modules, web apps, and proprietary applications

These are specialized package types with dedicated ArchWiki articles. Do not generalize from a normal application recipe:

- Fonts have naming, architecture, and fontconfig integration expectations.
- DKMS modules have a specific source tree and dkms dependency model.
- Kernel modules often need split module/support packages so multiple kernels can coexist.
- Web applications need a deliberate server/runtime, data, configuration, and service model.
- Proprietary/nonfree applications require careful license, redistribution, and source-availability review.

See [the ArchWiki coverage map](../../aur-workflow/references/archwiki-coverage.md) for the complete specialized guideline index.

## References

- [CMake package guidelines](https://wiki.archlinux.org/title/CMake_package_guidelines)
- [Meson package guidelines](https://wiki.archlinux.org/title/Meson_package_guidelines)
- [Python package guidelines](https://wiki.archlinux.org/title/Python_package_guidelines)
- [Go package guidelines](https://wiki.archlinux.org/title/Go_package_guidelines)
- [Rust package guidelines](https://wiki.archlinux.org/title/Rust_package_guidelines)
- [Node.js package guidelines](https://wiki.archlinux.org/title/Node.js_package_guidelines)
- [Java package guidelines](https://wiki.archlinux.org/title/Java_Package_Guidelines)
- [Electron package guidelines](https://wiki.archlinux.org/title/Electron_package_guidelines)
