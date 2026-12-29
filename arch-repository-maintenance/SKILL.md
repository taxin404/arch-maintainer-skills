---
name: arch-repository-maintenance
description: "Maintains Arch Linux packaging repositories beyond the AUR, including official Arch packaging Git repositories and custom pacman binary repositories. Use for pkgctl workflows, clean-chroot builds, version checks, authorized releases, repository metadata, signing, and publication."
---

# Arch repository maintenance

This skill covers two distinct repository models: official Arch Linux packaging repositories and independently operated custom binary repositories. They share PKGBUILD and makepkg fundamentals, but access controls, release procedures, and repository metadata differ. Do not mix their workflows.

For general lifecycle coordination, use arch-maintainer. For package-recipe design and review, use the source research, PKGBUILD, package standards, build, and quality skills.

## 1. Identify the repository model

| Model | Source of truth | Publication authority |
|---|---|---|
| Official Arch repository | Arch Linux packaging Git repository and current project policy | Authorized Arch project maintainers with required project permissions |
| Custom binary repository | Owner's Git repository, build pipeline, package files, database and signing keys | Repository owner or explicitly delegated publisher |
| AUR | AUR Git repository and web interface | AUR account with write access; use aur-maintenance |

An installed official package is not the same as its packaging Git repository. Determine package base, repository, architecture, current version, local checkout, and user's authority before editing or publishing.

## 2. Official Arch packaging repositories

### Access and authorization

Official packaging repositories are hosted in the Arch Linux GitLab namespace. Each package has its own Git repository containing its PKGBUILD and packaging files; official binary packages are released separately to the binary repositories. Public read access and write/release access are separate. A public HTTPS clone does not grant permission to push or release. Arch distinguishes Developers, who maintain the core repository, from Package Maintainers, who maintain extra and oversee AUR operations. The exact GitLab project role/permission must still be verified for the target repository. An AUR account or a GitLab login alone is not enough.

Check the installed devtools version and command help before relying on options:

~~~
pkgctl --version
pkgctl --help
pkgctl repo --help
~~~

The default repository clone uses SSH. For read-only HTTPS inspection, the documented form is:

~~~
pkgctl repo clone --protocol https pkgbase
~~~

The clone operation automatically invokes repo configure to synchronize distro specifications and makepkg.conf settings. Run pkgctl repo configure separately only when you need to reconfigure an existing clone. For an authorized maintainer with SSH access, the default clone protocol is SSH; use --protocol https for read-only access. Then inspect the checkout before editing:

~~~
cd pkgbase
git status --short --branch
git remote -v
git log -5 --oneline --decorate
~~~

Use pkgctl repo configure only when needed to resynchronize an existing checkout with current distro specifications and makepkg.conf settings. It also configures Git author/signing information from makepkg.conf and chooses SSH or read-only HTTPS based on the packager identity. Confirm behavior using pkgctl-repo-configure(1) and the installed devtools version.

Never request, copy, or expose access tokens or private SSH keys. Do not infer authorization from successful authentication alone. If the user lacks the required project role, keep work read-only or prepare a local patch for an authorized maintainer.

### Research and implement

Use the upstream source research and PKGBUILD skills. Compare the current recipe with the upstream release and the last official package version. Investigate dependency changes, ABI compatibility, compiler/toolchain changes, patches, service behavior, licensing, security fixes, source layout, and architecture support.

For official packages, apply current Arch package guidelines, not AUR-only submission rules. Read the relevant specialist language/framework guide. Keep the recipe minimal and reviewable. Update .SRCINFO or other generated metadata only according to the current repository workflow.

Before editing:
- Confirm the Git remote belongs to the intended Arch package repository.
- Record branch, package version, and current upstream state.
- Inspect PKGBUILD, patches, install files, .SRCINFO, commit history, and relevant issues.
- Preserve local modifications and unrelated work.
- Follow the repository's branch and review requirements; do not invent branch names or assume all packages share one promotion path.

### Build and verify

Prefer the official devtools build path:

~~~
pkgctl build
~~~

pkgctl build builds packages in a clean chroot. Inspect pkgctl build --help and pkgctl-build(1) before adding options.

- Understand clean-chroot recreation and build costs before using cleanup options.
- --nocheck disables the PKGBUILD check() function; do not use it to conceal an unexplained failure.
- --install-to-host requires a MODE argument (all or auto) and installs built packages on the host system. This changes the host and is not a routine validation step.
- --install-to-chroot FILE installs a package archive into the working chroot; use it only for a deliberately prepared dependency workflow.
- pkgctl build --release performs a publishing step after building. Release options can commit, tag, upload artifacts, or optionally update package databases. Never use them as build-test options.

Run appropriate additional checks:
- bash -n PKGBUILD and targeted ShellCheck review.
- namcap PKGBUILD and the resulting package archive.
- checkpkg or diffpkg when comparing against a repository package.
- Inspect package contents and metadata; test in a disposable environment.
- For packages that need upstream version tracking, pkgctl version setup can generate a starter .nvchecker.toml from the PKGBUILD source array. Review it: the file needs a section matching pkgbase and the correct upstream source/method.
- Use pkgctl version check only when that configuration is present. It reports up-to-date, out-of-date, and failed checks separately; exit status 2 means out-of-date packages were found, while 3 means some checks failed.
- pkgctl version upgrade can update pkgver, reset pkgrel to 1, and regenerate source checksums. Treat it as a convenience edit, not proof of upstream authenticity: independently verify the release and source URL, inspect the complete PKGBUILD diff, and review checksum provenance before accepting the changes.

A successful clean-chroot build proves that the package built in that environment. It does not prove runtime behavior, security, or reproducibility.

### Issues, releases and publication

pkgctl issue can interact with GitLab packaging issues. Inspect the target project and issue before creating, commenting on, editing, moving, closing, or reopening anything. These are collaborative/public actions and require explicit authorization.

pkgctl release is a publishing operation. It stages modified version-controlled files, creates a tag corresponding to pkgver, and uploads build artifacts. It updates a pacman database only when the explicit --db-update option is selected. pkgctl build can also trigger release behavior when its --release option is used. Never execute either path as a test.

Before an authorized release:
1. Confirm the user's official project role and write permission.
2. Confirm the repository, package base, branch, and release target.
3. Review the complete diff and staged files; exclude unrelated files and unintended build products.
4. Confirm the required clean-chroot build and tests succeeded.
5. Confirm version, pkgrel, metadata, signatures, and release notes.
6. Explain that publication changes the public Arch repository and obtain explicit approval.
7. Follow the current documented release workflow and verify the resulting commit, tag, upload, and repository state.

Do not run package database move/remove/update commands unless explicitly required, authorized, and reviewed for their exact impact.

### Moving an AUR package into an official repository

An AUR package does not become an official package merely because it builds successfully or receives enough votes. Promotion is a separate maintainer decision, and the destination repository determines the responsible Arch staff role:

- Package Maintainers maintain `extra` and oversee the AUR.
- Developers maintain `core`.
- Do not treat these roles as interchangeable. Verify both the user's staff role and their actual GitLab project permissions for the target repository.

For a package proposed for `extra`, follow the current [Package Maintainer guidelines](https://wiki.archlinux.org/title/Package_Maintainer_guidelines). The currently documented entry criteria include:
- The package must not already exist in any official Arch repository, and no other packager should already be preparing the same promotion.
- The package must meet the popularity threshold: at least 1% usage in pkgstats or 10 AUR votes.
- The documented automatic exceptions cover i18n packages, accessibility packages, drivers, dependencies (including makedepends and optdepends) of popular packages, and related packages in a collection where at least one member is popular.
- An addition outside those criteria must first be proposed on the `aur-general` mailing list, with the reason for the exception; agreement from three other Package Maintainers is required.
- A Package Maintainer is not obligated to promote a package even when it has many votes. Popularity is an eligibility criterion, not an entitlement.

Before an `extra` promotion:
- Review usefulness, upstream health, maintenance burden, security, architecture support, dependencies, and clean-chroot build/test evidence.
- Ensure the package meets official package-source licensing requirements, including the exact Arch 0BSD LICENSE and REUSE.toml. Rewrite AUR packaging files that are not appropriately licensed; do not relabel third-party files.
- Follow the current target repository's contribution/review process. These `extra` criteria must not be assumed to define the separate `core` admission process.
- When promoting from the AUR to `extra`, the current Package Maintainer guidelines recommend increasing `pkgrel` by one to support smooth upgrades for users of the AUR package.

Only after the package has been accepted into the official packaging workflow should the authorized maintainer create/clone its official Git packaging repository with `pkgctl repo create/clone`. `pkgctl repo create` creates a new package repository in the canonical GitLab namespace and requires valid GitLab API authentication; `--clone` clones it after creation. With no package-base argument, it attempts to create a repository from the PKGBUILD in the current working directory. This command creates a Git packaging repository; it does not itself approve a package for an official binary repository or grant the caller maintainer authority. Verify the target, staff role, project permissions, authentication scope, and acceptance decision before running it. Do not invent a universal promotion request command or automatically migrate an AUR Git repo into an official repository.

## 3. Retire an official package into the AUR

If an official package is intentionally being removed from the official repositories but should remain available as a community-maintained package, current devtools provides:

~~~sh
pkgctl aur drop-from-repo
~~~

This command requires a local Git clone of the official package repository. It reconfigures the checkout for AUR compatibility, pushes it to the AUR, and then removes the package from the official repositories. By default it also disowns the AUR package; `--no-disown` suppresses that behavior. `--force` force-pushes and overwrites the remote AUR repository.

This is a combined public transition across two repositories, not a diagnostic or build command. Before invoking it:
- Confirm the role that controls the source repository: a Package Maintainer for a package in `extra`, or a Developer for a package in `core`. Verify actual GitLab project permissions as well; do not infer write access from an AUR account or a generic login.
- Confirm the user's AUR write authority for the destination package.
- Confirm the retirement/transfer decision and target pkgbase.
- Inspect the AUR target and remote history; do not assume it is empty.
- Review the local package recipe and ensure the AUR-compatible packaging source includes the required AUR files and source licensing.
- Explain the default AUR disown behavior and the effects of `--no-disown`/`--force`.
- Obtain explicit approval for the complete transition. Never use `--force` as a conflict-resolution shortcut.

If the user only wants to prepare the package for community maintenance, stop at a reviewed local handoff rather than executing this transition.

## 4. Custom pacman binary repositories

A custom repository is maintained by its owner, not by Arch Linux. The owner is responsible for builds, signatures, database consistency, hosting, availability, key distribution, and support.

### Build and stage

- Maintain PKGBUILDs and support files in version control.
- Use stable source inputs and verified checksums/signatures.
- Build as an unprivileged user, preferably in a clean chroot.
- Run tests and inspect package archives before publication.
- Keep package artifacts, repository databases, signatures, and private signing keys separate from the source checkout.
- Never publish a partially built or unreviewed set of packages.

### Repository database and signatures

repo-add creates or updates the pacman repository database from package archives. repo-remove removes package entries. Confirm exact syntax with repo-add(8) and the installed tool's help.

Example for a reviewed package archive:

~~~
repo-add /srv/repo/custom.db.tar.zst /srv/repo/package-1.2.3-1-x86_64.pkg.tar.zst
~~~

Update only the intended package version. Do not use shell lexical sorting to choose the latest version; use pacman's version semantics. Keep package archives and the database available together at the configured server path.

When repository signing is enabled, sign package archives using makepkg's --sign (and --key when selecting a specific key), then generate and sign the repository database with repo-add --sign. repo-add can embed an adjacent package .sig file into the database automatically; its --key option selects the database-signing key, and --verify checks the existing database signature before updating it. Verify signatures independently before publication. Never generate or publish a signature with an unknown or unintended key.

### Publish safely

Treat publication as a transaction:
1. Build all target packages and verify metadata and signatures.
2. Generate the repository database from the exact reviewed package set.
3. Sign packages and the database when signing is enabled.
4. Verify the database contains the intended versions and signatures.
5. Publish packages and database atomically, or stage them and switch to the new set atomically where hosting permits it.
6. Verify public URLs and signatures from a clean client configuration.
7. Keep the previous known-good database and artifacts available for rollback.

Do not delete old artifacts until checking whether clients, mirrors, rollback procedures, or cached database snapshots still depend on them.

### Client configuration

A custom repository is configured in pacman.conf with its own section and Server URL. Use a deliberate signature policy appropriate to the owner's trust model. Never recommend SigLevel = Never or broad trust settings as a convenience workaround.

Distribute the repository signing key through an authenticated channel and explain how clients establish trust. A public key downloaded from the same untrusted location as an unsigned repository is not independent authentication.

Back up and inspect an existing pacman.conf before changing it. Preserve other repositories and ask before modifying system configuration. Prefer testing with a disposable pacman configuration/database before system-wide sync.

## 5. Long-term repository operations

Track upstream releases, security advisories, dependency/ABI changes, build failures, package signatures, database consistency, key expiration/rotation/revocation, hosting availability, stale artifacts, client configuration, and user reports.

Only claim continuous monitoring when a scheduled job, CI pipeline, or monitoring system has actually been configured and verified.

## Primary references

- [Arch build system](https://wiki.archlinux.org/title/Arch_Build_System)
- [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [Package maintainers](https://wiki.archlinux.org/title/Package_Maintainers)
- [Package Maintainer guidelines](https://wiki.archlinux.org/title/Package_Maintainer_guidelines)
- [Arch terminology](https://wiki.archlinux.org/title/Arch_terminology)
- [DeveloperWiki: Staff Services](https://wiki.archlinux.org/title/DeveloperWiki:Staff_Services)
- [Arch build system](https://wiki.archlinux.org/title/Arch_build_system)
- [Building in a clean chroot](https://wiki.archlinux.org/title/DeveloperWiki:Building_in_a_clean_chroot)
- [devtools(7)](https://man.archlinux.org/man/devtools.7)
- [pkgctl(1)](https://man.archlinux.org/man/pkgctl.1)
- [pkgctl-repo(1)](https://man.archlinux.org/man/pkgctl-repo.1)
- [pkgctl-repo-clone(1)](https://man.archlinux.org/man/pkgctl-repo-clone.1)
- [pkgctl-repo-create(1)](https://man.archlinux.org/man/pkgctl-repo-create.1)
- [pkgctl-repo-configure(1)](https://man.archlinux.org/man/pkgctl-repo-configure.1)
- [pkgctl-auth(1)](https://man.archlinux.org/man/pkgctl-auth.1)
- [pkgctl-aur(1)](https://man.archlinux.org/man/pkgctl-aur.1)
- [pkgctl-aur-drop-from-repo(1)](https://man.archlinux.org/man/pkgctl-aur-drop-from-repo.1)
- [pkgctl-build(1)](https://man.archlinux.org/man/pkgctl-build.1)
- [pkgctl-release(1)](https://man.archlinux.org/man/pkgctl-release.1)
- [pkgctl-version(1)](https://man.archlinux.org/man/pkgctl-version.1)
- [pkgctl-version-setup(1)](https://man.archlinux.org/man/pkgctl-version-setup.1)
- [pkgctl-version-check(1)](https://man.archlinux.org/man/pkgctl-version-check.1)
- [pkgctl-version-upgrade(1)](https://man.archlinux.org/man/pkgctl-version-upgrade.1)
- [makepkg(8)](https://man.archlinux.org/man/makepkg.8)
- [repo-add(8)](https://man.archlinux.org/man/repo-add.8)
