# Low-resource and remote package builds

## Purpose

Package maintenance does not have to stop because the maintainer's computer cannot compile the software. Separate local package-maintenance work from compilation:

- Research upstream releases, provenance, licenses, dependencies, and source integrity.
- Review and edit PKGBUILD files, patches, install scripts, and .SRCINFO.
- Run static checks and verify sources after reviewing the recipe.
- Delegate compilation and package creation to a trusted machine with a suitable Arch Linux environment.
- Retrieve and inspect build logs and package artifacts before deciding whether to publish.

This does not turn a source-based package into a binary AUR package. AUR distributes package recipes. Users installing a normal source-based AUR package still build it locally.

## 1. Assess the local machine

Inspect the machine before selecting a build location:

~~~sh
uname -m
nproc
free -h
df -h . "${TMPDIR:-/tmp}"
~~~

Compare available CPU, memory, and disk space with the package's expected build requirements, upstream build documentation, and prior logs. There is no universal RAM/CPU threshold that classifies every package.

Lowering parallelism (for example, MAKEFLAGS=-j1) can reduce concurrent compiler memory use. It cannot reduce the peak memory required by a single compiler process, so do not present it as a guaranteed fix for a build that exceeds available RAM.

## 2. Keep maintenance work local

When local compilation is impractical, the agent can still:

1. Research the exact upstream release and inspect source provenance.
2. Review the existing recipe and every file it executes or references.
3. Update PKGBUILD metadata and source definitions using verified facts.
4. Verify source downloads and integrity values after reviewing the recipe.
5. Run static checks such as bash -n and review the complete diff.
6. Generate and compare .SRCINFO only after reviewing the PKGBUILD; makepkg --printsrcinfo evaluates the PKGBUILD and is not a safe inspection method for untrusted recipes.
7. Record build, archive, and runtime checks as pending until a remote build actually completes.

Do not claim a package is built or fully validated merely because these maintenance steps passed.

## 3. Choose a remote builder

### Option A — A trusted Arch Linux machine you control

For AUR packages, this is the most flexible route. Use a trusted remote Arch Linux host or build machine with enough CPU, RAM, and disk. Prefer a clean chroot using current devtools tooling.

Transfer only the reviewed package-maintenance working tree and required inputs. Build as an unprivileged user. Retrieve the resulting package archives and logs. Do not copy private SSH keys, GPG private keys, signing keys, passwords, or unrelated user data to the build host.

The host should match the package's target architecture unless a deliberate, verified cross-build setup is being used. If an AUR dependency is required, build it separately and provide the resulting package archive to the chroot; do not assume a clean chroot can resolve arbitrary AUR dependencies.

Use the current installed man pages for pkgctl build, makechrootpkg, and devtools before using version-sensitive options. Record whether the result came from a devtools clean chroot, a plain remote makepkg build, or a container.

### Option B — GitHub Actions with a disposable Arch container

The optional template at [the GitHub Actions workflow template](../templates/github-actions-arch-build.yml) is for a GitHub repository containing the package recipe.

Important limitations:

- The AUR Git host does not run GitHub Actions. A package stored only on aur.archlinux.org needs a separate GitHub mirror or another repository containing the same reviewed PKGBUILD and related files.
- Copy the template into that repository as .github/workflows/arch-package-build.yml, review it, and enable Actions. It targets x86_64 using a GitHub-hosted Ubuntu runner and the official archlinux:base-devel container image.
- The job updates the Arch container, installs Git for makepkg's Git VCS source handler, checks PKGBUILD syntax, and runs Namcap on both the recipe and built archive using the installed version's configured rules. An `E:` finding in either audit fails the job; warnings remain non-fatal. It compares generated .SRCINFO with the committed file, verifies sources, and runs makepkg. It uploads package archives, build logs, environment information, and static archive reports as workflow artifacts.
- This is an isolated Arch Linux container build, not a devtools clean-chroot build. Do not report it as a clean chroot.
- The workflow never pushes to the AUR, does not install the package on the runner, sign packages, publish packages, or modify Git refs.
- The runner and container have finite time, RAM, and disk. Very large packages may exceed them. Check current GitHub runner specifications and service limits before relying on a particular capacity.
- The Arch image and rolling repositories change over time. Record the build environment and date; a successful build is evidence for that environment, not proof of reproducibility.
- The template resolves dependencies from the configured Arch package databases. AUR-only dependencies need to be built separately and provided through a trusted process; the template does not fetch arbitrary AUR dependencies.

The template uses a GitHub-hosted runner, read-only repository permissions, and no secrets. It uses pull_request, not pull_request_target. Do not change it to expose credentials to untrusted package code, and do not run untrusted pull requests on a self-hosted runner.

Before sending a package's code, build inputs, logs, or binary artifact to a third-party CI service, confirm that sharing and retention are acceptable. For private, proprietary, restricted, or sensitive inputs, use a trusted private builder and storage, or build locally. Do not upload artifacts when redistribution or retention is not permitted.

### Option C — Arch's official offload build service

Arch devtools documents pkgctl build --offload and the build.archlinux.org host. This service is intended for Arch Linux Developers and Package Maintainers with the required staff access and account setup; it is not a general remote-build service for ordinary AUR maintainers. Do not suggest or attempt it for a user who lacks that access.

Follow current Arch Package Maintainer guidance for the staff workflow. Never transfer private signing keys to the remote build server.

## 4. Review remote results

A successful remote job is build evidence only. Before using its result:

1. Confirm the workflow run, repository, branch, exact commit SHA, target architecture, and build timestamp.
2. Download artifacts from that same successful run. Do not use artifacts from another branch or older run.
3. Record a SHA-256 digest for each downloaded archive and preserve the build log/environment report.
4. Inspect package metadata and archive paths as an unprivileged user. Review permissions, symlinks, dependencies, and file placement.
5. Run namcap on the PKGBUILD and built archive using rules supported by the installed version. Treat any `E:` finding as an audit failure; warnings should be reviewed but are not automatically fatal in this template. Do not assume a legacy rule name is available in every version. Dependency analysis may invoke ldd on packaged ELF files; statically inspect unknown ELF files in isolation before enabling or running that analysis.
6. Perform functional tests in a disposable Arch environment when required. CI build success does not prove installation, runtime behavior, upgrade/removal behavior, security, or reproducibility.
7. Rebuild if the package recipe or relevant source input changes.

Do not claim a clean-chroot build, archive audit, or functional test unless the corresponding evidence exists.

## 5. Keep publication separate

Remote build success must never trigger automatic publication.

For AUR maintenance, publication is a reviewed Git commit containing the PKGBUILD and current .SRCINFO pushed to the AUR Git repository. A GitHub Actions artifact is not an AUR binary package and must not be pushed into the AUR repository as a substitute for the recipe.

The user or maintainer must explicitly authorize the AUR push. Keep AUR SSH credentials, package-signing credentials, and other secrets out of CI. Never add a deployment step to this template.

## 6. Report the actual validation level

Report each stage separately:

- **Research/static maintenance:** upstream facts, source integrity, recipe review, syntax checks, and .SRCINFO comparison.
- **Remote build:** exact builder, architecture, environment, commit, command, and result.
- **Archive audit:** metadata, paths, permissions, dependency findings, and tools actually run.
- **Functional validation:** exact install/run/upgrade/remove tests and disposable environment.
- **Publication:** only if separately authorized and completed.

If the remote builder is unavailable or fails, keep the recipe work, record the blocker and logs, and stop before claiming build success or publishing.

## References

- [Arch devtools manual](https://man.archlinux.org/man/devtools.7)
- [pkgctl-build(1)](https://man.archlinux.org/man/pkgctl-build.1)
- [makechrootpkg(1)](https://man.archlinux.org/man/makechrootpkg.1)
- [ArchWiki: Building in a clean chroot](https://wiki.archlinux.org/title/DeveloperWiki:Building_in_a_clean_chroot)
- [ArchWiki: Package Maintainer guidelines](https://wiki.archlinux.org/title/Package_Maintainer_guidelines)
- [Arch Developer Manual: Staff services](https://manual.archlinux.page/staff/staff-services/)
- [GitHub-hosted runner specifications](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [GitHub Actions secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
