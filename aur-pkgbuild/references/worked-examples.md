# Worked package-maintenance scenarios

These examples show how to reason about common package shapes. They are deliberately illustrative, not ready-to-build PKGBUILDs: all source URLs use the reserved \`example.invalid\` domain and all checksums are placeholders. Never copy them into a real package without replacing every value with verified project-specific data and reviewing the current Arch guidelines.

For every scenario, start with \`arch-maintainer\`, establish the source of truth, inspect upstream and existing official/AUR packages, and keep an evidence record. The linked specialist guide is the authoritative workflow within this repository; the live Arch documentation and installed man pages take precedence when details change.

## 1. Stable source release

**Use when:** upstream publishes a versioned source release and the user wants the stable release. Do not make a VCS package merely because the upstream project also has a Git repository.

**Research first:**
- Confirm the release and date on the authoritative upstream project.
- Prefer the upstream-maintained release archive over an automatically generated source snapshot when one is provided.
- Verify the archive checksum or detached signature through an authenticated, independent source.
- Inspect build instructions, package dependencies, license files, install paths, and architecture support.

Illustrative skeleton only:

\`\`\`bash
pkgname=example
pkgver=1.2.3
pkgrel=1
pkgdesc='Illustrative stable source package'
arch=('x86_64')
url='https://example.invalid/example'
license=('MIT')
makedepends=('cmake')
source=("$pkgname-$pkgver.tar.gz::$url/releases/$pkgver.tar.gz")
sha256sums=('REPLACE_WITH_VERIFIED_SHA256')

build() {
  cmake -B build -S "$pkgname-$pkgver" \\
    -D CMAKE_BUILD_TYPE=None \\
    -D CMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
\`\`\`

Adapt the source directory, backend, dependencies, flags, tests, and install target to the real project. Do not keep \`check()\` if upstream does not provide meaningful tests. If tests are not run, record why. Replace the placeholder checksum with the authenticated value for this exact archive; never use this example checksum in a real PKGBUILD.

**Before handoff:** review \`bash -n\`, ShellCheck, \`namcap PKGBUILD\`, generated \`.SRCINFO\`, a normal-user build, clean-chroot build, archive contents, dependencies, and functional behavior as appropriate. See [upstream source research](../../aur-source-research/SKILL.md), [PKGBUILD authoring](../SKILL.md), and [quality assurance](../../aur-quality/SKILL.md).

## 2. Moving Git/VCS package

**Use when:** the package intentionally tracks development commits rather than stable releases. Prefer a stable source package when that satisfies the user's goal.

Illustrative skeleton only:

\`\`\`bash
pkgname=example-git
pkgver=1.2.3.r4.g0123456
pkgrel=1
pkgdesc='Illustrative development snapshot'
arch=('x86_64')
url='https://example.invalid/example'
license=('MIT')
makedepends=('git' 'cmake')
source=("$pkgname::git+https://example.invalid/example.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\\1.g/'
}

build() {
  cmake -B build -S "$srcdir/$pkgname" \\
    -D CMAKE_BUILD_TYPE=None \\
    -D CMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
\`\`\`

This version function assumes upstream tags are meaningful and consistently named. Validate its actual output and ordering with \`vercmp\`; choose a different strategy if the project's history does not support it. A moving branch commonly uses \`SKIP\` because the checkout changes; this is not permission to skip checksums for release archives. For immutable Git sources, check the current \`PKGBUILD(5)\` behavior for deterministic source-export checksums.

A VCS recipe may need an upstream source revision update without a packaging Git commit. Do not commit solely because \`pkgver()\` prints a newer value after upstream commits; commit when the recipe or supporting files actually change. Remember that \`makepkg --nobuild\` still executes \`prepare()\`; it is not a passive inspection operation.

**Before handoff:** confirm the exact selector, VCS client dependency, submodules, version ordering, and whether a stable release is more appropriate. See [VCS packages](../../aur-vcs/SKILL.md) and [VCS versioning](../../aur-vcs/references/versioning-and-maintenance.md).

## 3. Prebuilt binary package (\`-bin\`)

**Use when:** upstream distributes a prebuilt deliverable and the package is intentionally not compiling from source. A \`-bin\` suffix is commonly used when upstream source is available; Java is an explicit naming exception in the AUR guidance. For non-free software whose source is unavailable, the specific Arch nonfree guideline says not to use \`-bin\`. Confirm the live rule before choosing a name.

There is no safe universal binary-install function. First establish:
- Whether upstream permits redistribution of the archive, extracted files, libraries, fonts, and update metadata.
- Whether the artifact is an archive, AppImage, self-extracting installer, or another format; inspect rather than blindly execute it.
- Its actual architecture and ELF interpreter/ABI requirements. A prebuilt x86_64 binary is not \`arch=('any')\`.
- Whether it bundles private libraries or needs official runtime dependencies.
- Its license/EULA, notices, update mechanism, and whether users must obtain a restricted file themselves.

An illustrative source declaration (not a buildable package):

\`\`\`bash
pkgname=example-bin
pkgver=1.2.3
pkgrel=1
arch=('x86_64')
source=("https://example.invalid/downloads/example-$pkgver-linux-x86_64.tar.zst")
sha256sums=('REPLACE_WITH_VERIFIED_SHA256')
\`\`\`

Do not write a real \`package()\` function until the archive layout, license, redistribution permission, runtime requirements, and expected installation paths are known. Do not bypass vendor authentication, DRM, regional restrictions, or redistribution terms. Do not bundle a system library merely because upstream included it.

**Before handoff:** verify the precise release asset and checksum/signature; inspect file types, ELF metadata, permissions, embedded libraries and license notices; then audit the resulting archive. See [source research](../../aur-source-research/SKILL.md) and [specialized package types](specialized-packages.md).

## 4. Split package from one source tree

**Use when:** one upstream source tree produces distinct outputs that users may install separately, such as a library and a command-line tool.

Illustrative structure only:

\`\`\`bash
pkgbase=example-suite
pkgname=('examplelib' 'examplecli')
pkgver=1.2.3
pkgrel=1
pkgdesc='Illustrative split package'
arch=('x86_64')
url='https://example.invalid/example-suite'
license=('MIT')
makedepends=('cmake')
source=("$pkgbase-$pkgver.tar.gz::$url/releases/$pkgver.tar.gz")
sha256sums=('REPLACE_WITH_VERIFIED_SHA256')

build() {
  cmake -B build -S "$pkgbase-$pkgver" \\
    -D CMAKE_INSTALL_PREFIX=/usr \\
    -DBUILD_SHARED_LIBS=ON
  cmake --build build
}

package_examplelib() {
  pkgdesc='Illustrative shared library'
  depends=('gcc-libs')
  DESTDIR="$pkgdir" cmake --install build --component Runtime
}

package_examplecli() {
  pkgdesc='Illustrative command-line client'
  depends=('examplelib')
  install -Dm0755 build/examplecli "$pkgdir/usr/bin/examplecli"
}
\`\`\`

This example assumes upstream actually defines a CMake Runtime component and creates the shown executable; most projects will need different install commands. The package function names must match the split package names. Directories, components, binaries, metadata, and dependency relationships must be verified against the real build output.

Important makepkg behavior: package-specific \`depends\` set inside \`package_<name>()\` describes runtime dependencies for that split output. It is not used to resolve packages needed before the build; put all build-time requirements in the global \`depends\` and \`makedepends\` arrays. Common metadata defaults globally, and supported fields can be overridden in each packaging function.

**Before handoff:** inspect every produced archive independently, ensure files are not duplicated or omitted, check each package's dependency/architecture/license metadata, and regenerate and review \`.SRCINFO\`. See [PKGBUILD(5), package splitting](https://man.archlinux.org/man/PKGBUILD.5).

## 5. Web application or system service

**Use when:** upstream software is a long-running daemon or web application. Treat code, configuration, persistent state, cache, and runtime files as different classes of data.

**Design checklist:**
- Use a dedicated unprivileged service account; declare it through a \`sysusers.d\` file rather than arbitrary user-creation shell in a PKGBUILD or install script.
- Put persistent state under an application-specific \`/var/lib\` directory, configuration under \`/etc\` when system-wide configuration is required, cache under \`/var/cache\`, and volatile data under \`/run\`, according to the actual upstream needs.
- Keep application code and static assets root-owned; make only necessary state directories writable by the service.
- Ship a systemd unit with explicit \`User=\`/\`Group=\`, narrowly scoped writable paths, and compatible sandboxing. Review the app's bind address, database, secret, migration, backup, and reverse-proxy assumptions.
- Use \`tmpfiles.d\` or systemd directory directives where appropriate. Do not recursively make the application tree writable.
- Do not place user data, secrets, generated credentials, or machine-specific state in the package archive.
- Do not enable or start the service from a PKGBUILD function or package install script. Installation should provide the unit; the system administrator decides when to enable/start it.
- Preserve user data during upgrades and removal; never remove application state without an explicit, documented user action.

Illustrative systemd unit excerpt only:

\`\`\`ini
[Service]
User=example
Group=example
ExecStart=/usr/bin/example-server --config /etc/example/config.toml
StateDirectory=example
ConfigurationDirectory=example
ProtectSystem=strict
ProtectHome=true
PrivateTmp=true
NoNewPrivileges=true
\`\`\`

The exact user/group provisioning, writable paths, command-line flags, and sandbox directives must be validated against upstream behavior and the installed systemd version. \`StateDirectory=\` and \`ConfigurationDirectory=\` are examples, not universal requirements.

**Before handoff:** test install, first start, configuration changes, upgrade, backup/restore, and removal in a disposable Arch VM. Confirm service state and persistent data survive expected transactions. See the [Web application package guidelines](https://wiki.archlinux.org/title/Web_application_package_guidelines) and [specialized package guide](specialized-packages.md).

## Common close-out record

For every real package scenario, record the upstream version/tag/commit, source and integrity evidence, PKGBUILD and metadata changes, tools/environment, exact build/test/archive results, publication state, and unresolved risks. Never report a build, runtime test, reproducibility check, or publication that was not actually performed.
