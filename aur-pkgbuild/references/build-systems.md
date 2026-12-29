# Build-system packaging patterns

These are informed starting points, not universal recipes. Inspect upstream build files, follow the matching specialist Arch package guideline, and confirm each command against the installed tool version. Every phase must use declared source inputs and place final files under $pkgdir.

## Shared rules

- Discover the actual build system from its manifests and upstream build documentation.
- Declare build-only tools in makedepends, runtime requirements in depends, and test-only tools in checkdepends.
- Do not list base-devel members redundantly.
- Preserve makepkg's compiler/linker flags. Build systems can override them, so inspect generated build commands.
- Ensure every dependency needed for an offline build is included in the source/cache preparation workflow.
- Do not access the user's home directory, system configuration, or host package files as build inputs.
- Do not fetch arbitrary source archives or run undocumented download commands in package(). Acquire declared sources through makepkg and use prepare() to stage explicitly pinned inputs.
- Some language-specific Arch workflows, notably npm packaging, document package-manager installation steps. Treat these as exceptions: inspect their exact inputs, lockfiles, cache behavior, lifecycle scripts, and network access.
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
- The check() example only works when upstream registers tests using enable_testing() and/or add_test(). Inspect the project before adding it.
- Review FetchContent and ExternalProject declarations. Prefer adding each required source archive to the PKGBUILD source array with a verified checksum. Point CMake at staged sources with the appropriate FETCHCONTENT_SOURCE_DIR_<NAME> option, or use FETCHCONTENT_FULLY_DISCONNECTED=ON after all dependencies are staged. Do not allow undeclared configure/build-time downloads.
- Choose the generator/build tool deliberately and declare it in makedepends.

## Meson

Preferred Arch-oriented wrapper:

~~~
build() {
  arch-meson "$pkgname-$pkgver" build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
~~~

If using Meson directly, pass --prefix=/usr and normally --buildtype=plain. arch-meson is a wrapper included with Meson that applies Arch-oriented options. Prefer meson setup explicitly over the ambiguous bare meson invocation.

If upstream uses downloadable Meson subprojects, inspect the wrap definitions and fetch only the required subprojects in prepare(), for example:

~~~
prepare() {
  meson subprojects download --sourcedir="$srcdir/$pkgname-$pkgver"
}
~~~

This is only needed when the project actually uses downloadable subprojects. Do not bundle a subproject that should be provided by a system library.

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

check() {
  cd "$pkgname-$pkgver"
  go test -mod=readonly ./...
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
}
~~~

This illustrative package() assumes the build command produces one executable named pkgname. Adapt it for upstream's actual output name, command path, tests, multiple binaries, configuration, data files, and documentation. The sample check() assumes tests can run with the dependencies fetched in prepare(). Projects without Go modules may need a go.mod generated during prepare(), but running go mod init/tidy can resolve changing dependencies and harm reproducibility; prefer fixing that upstream or document the compromise. If vendor/modules.txt exists and is current, -mod=vendor may be appropriate. Many upstream Makefiles overwrite GOFLAGS; inspect the actual build commands and patch them to respect packaging flags or invoke go build directly only after confirming the intended build targets.

## Rust / Cargo

The following is a starting point for a stable-toolchain project with a valid Cargo.lock and a single executable whose package name matches its binary name. Adapt package() for libraries, multiple binaries, assets, and other installable files.

~~~
prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  if [[ ! -f rust-toolchain && ! -f rust-toolchain.toml ]]; then
    export RUSTUP_TOOLCHAIN=stable
  fi
  local host_triple
  host_triple="$(rustc -vV | sed -n 's/^host: //p')"
  [[ -n "$host_triple" ]] || return 1
  cargo fetch --locked --target "$host_triple"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  if [[ ! -f rust-toolchain && ! -f rust-toolchain.toml ]]; then
    export RUSTUP_TOOLCHAIN=stable
  fi
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  cargo test --frozen
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm0755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
~~~

- Cargo.lock must exist and be consistent with Cargo.toml for --locked/--frozen. Do not invent or silently regenerate a lockfile for a release package.
- The target triple in cargo fetch must match the build host/target; the example derives the host triple from the active rustc. Cross-compilation requires the intended target triple instead.
- The conditional RUSTUP_TOOLCHAIN assignment avoids overriding an upstream rust-toolchain or rust-toolchain.toml file. If upstream requires nightly and has no toolchain file, set RUSTUP_TOOLCHAIN=nightly deliberately.
- --locked prevents Cargo.lock changes. --frozen additionally prevents network access during later Cargo commands, using the cache populated in prepare().
- Use --all-features only if that is the intended package configuration. Feature selection changes dependencies and resulting behavior.
- Cargo fetch should be in prepare() so later phases can run offline.

## Node.js

Arch's Node.js package guideline documents these common conventions:
- Prefix library packages with nodejs-; standalone applications generally use the application name.
- Prefer a versioned upstream or npm registry tarball source. For an unscoped package, the registry pattern is https://registry.npmjs.org/NAME/-/NAME-VERSION.tgz; use npm view NAME@VERSION dist.tarball for complex/scoped packages.
- Declare npm in makedepends if it is used.
- Use noextract for an npm tarball when npm should process the archive directly.
- Keep npm's cache under $srcdir rather than polluting a user's $HOME cache.

A simple unscoped registry-tarball install follows this documented shape. Define the upstream npm package name and alias the downloaded filename in the source array so noextract and package() use the exact same name:

~~~
_npmname='upstream-npm-package-name'
source=("${_npmname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/${_npmname}-${pkgver}.tgz")
noextract=("${_npmname}-${pkgver}.tgz")
makedepends=('npm')

# Add the SHA-256 checksum for this exact tarball in sha256sums.

package() {
  npm install -g --offline --cache "$srcdir/npm-cache" --prefix "$pkgdir/usr" "$srcdir/${_npmname}-${pkgver}.tgz"
}
~~~

This is not a complete template for every Node project. The --cache option keeps npm writes inside the package build tree rather than the maintainer's home directory; --offline prevents the package() step from silently fetching dependencies. This minimal install pattern is suitable only when the tarball can be installed from the staged inputs (for example, it has no uncached transitive dependencies). For a dependency tree or project-specific build step, inspect package.json, package-lock.json/npm-shrinkwrap.json, npm scripts, native addons, and lifecycle scripts. Fetch and stage the exact locked dependency graph during an earlier reviewed phase, such as prepare(), with all required inputs declared and integrity checked; then keep packaging offline. Review any lifecycle scripts that would execute during dependency preparation. Do not treat a cache directory by itself as proof that dependencies are pinned or available offline.

After packaging, inspect files for references to $srcdir or $pkgdir and inappropriate npm install metadata. Do not blindly delete underscore-prefixed JSON fields: review output and use narrowly targeted cleanup only when a field is confirmed to be build-time metadata. Never execute third-party lifecycle scripts without reviewing what they do.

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
