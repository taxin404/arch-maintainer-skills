# Clean chroot build workflow

A build on the maintainer's workstation can pass because undeclared libraries, headers, or tools happen to be installed. A clean chroot exposes hidden dependencies and is the preferred final test before publishing an AUR package.

## Fast path with devtools

Install devtools from the official repositories and run the current pkgctl build command from the directory containing the PKGBUILD:

~~~
pkgctl build
~~~

The devtools helper chooses the clean-chroot build path. Check the installed pkgctl-build(1) man page before passing less common flags because devtools interfaces evolve.

Where an AUR package depends on another locally built package, build the prerequisite first and provide the resulting package archive to the chroot build using the current pkgctl build interface's package-install option (ArchWiki documents -I for package archives). Supply each required AUR-built dependency explicitly; do not assume the chroot can resolve arbitrary AUR packages.

## Traditional devtools helpers

The devtools package also provides repository-specific build scripts such as extra-x86_64-build. These initialize/update a clean chroot matrix and build in an isolated environment. Their target repository and architecture are part of the selected script name/configuration.

Use them only after reviewing the current man page and configuration for the installed devtools version. Do not copy historical chroot commands with hard-coded repository paths without checking them.

## What a clean chroot proves

It is useful evidence that:

- All declared build dependencies are available.
- The package does not accidentally link to libraries installed only on the maintainer's host.
- The package build can run with the controlled configuration used by the chroot.
- The package's source preparation/build stages do not depend on untracked files from the user's home directory.

It does not prove that the package is secure, functionally correct, reproducible, or free of undeclared runtime dependencies. Follow with archive review, namcap, and functional tests.

## AUR dependencies

AUR packages cannot be installed from official sync databases unless they have already been built and made available as package archives. Build AUR dependencies in dependency order. Pass those archives into the target chroot rather than adding AUR helpers or enabling untrusted repositories inside the chroot.

## Report the evidence accurately

State whether the result came from:
- a full devtools clean chroot build,
- a local host build,
- or a manually configured/chroot-like container.

Do not call a normal makepkg run a clean chroot build. Record the command, target repository/architecture, tool version, supplied package archives, and build result.

## References

- [Building in a clean chroot](https://wiki.archlinux.org/title/Building_in_a_clean_chroot)
- [Arch Build System](https://wiki.archlinux.org/title/Arch_Build_System)
- [devtools project](https://gitlab.archlinux.org/archlinux/devtools)
- [pkgctl-build(1)](https://man.archlinux.org/man/pkgctl-build.1)
