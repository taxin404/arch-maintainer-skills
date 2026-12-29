# ArchWiki coverage map for AUR work

Research baseline: 2026-12-29. ArchWiki is a live, community-maintained knowledge base. This map is a coverage and routing index, not a claim that every unrelated ArchWiki article has been read or that the contents below cannot change. Before relying on version-sensitive details, open the linked article and check the installed man page or upstream tool documentation.

## Core AUR knowledge

| Topic | Primary article | Load when |
|---|---|---|
| What the AUR contains and how users participate | [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) | Explaining AUR trust, browsing, cloning, voting, comments, or manual usage |
| Submission rules, Git publishing, requests, maintainer etiquette | [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines) | Creating, updating, adopting, disowning, merging, or deleting package bases |
| Helper capabilities and risks | [AUR helpers](https://wiki.archlinux.org/title/AUR_helpers) | Selecting or troubleshooting yay, paru, pikaur, aura, or another helper |
| PKGBUILD fields and functions | [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) | Authoring or reviewing package recipes |
| Package creation workflow | [Creating packages](https://wiki.archlinux.org/title/Creating_packages) | End-to-end package design and build process |
| AUR metadata format | [.SRCINFO](https://wiki.archlinux.org/title/.SRCINFO) | Regenerating or checking metadata, especially split packages |
| Build tool and config | [makepkg](https://wiki.archlinux.org/title/Makepkg) | Building, source verification, config, build flags, or cleanup |
| General package requirements | [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines) | Naming, dependencies, file layout, licensing, package etiquette |
| Official package source workflows | [Arch Build System](https://wiki.archlinux.org/title/Arch_Build_System) | Distinguishing official package sources/devtools from AUR |
| Isolated builds | [Building in a clean chroot](https://wiki.archlinux.org/title/Building_in_a_clean_chroot) | Final build validation and dependency discovery |
| Automated checks | [namcap](https://wiki.archlinux.org/title/Namcap) | PKGBUILD and archive sanity checks |
| Reproducibility | [Reproducible builds](https://wiki.archlinux.org/title/Reproducible_builds) | Deterministic outputs and rebuild verification |
| System package manager | [pacman](https://wiki.archlinux.org/title/Pacman) | Installing, upgrading, removing, querying, or recovering packages |
| Signature trust | [Pacman package signing](https://wiki.archlinux.org/title/Pacman/Package_signing) | Package signatures, keyrings, and trust configuration |
| Partial-upgrade safety | [Partial upgrades](https://wiki.archlinux.org/title/Partial_upgrade) | Diagnosing broken systems after database-only syncs |

## Specialized package guideline catalogue

The [Arch package guidelines index](https://wiki.archlinux.org/title/Arch_package_guidelines) currently links the following specialist articles. A task involving one of these technologies must consult its dedicated guideline instead of assuming that a generic PKGBUILD example is sufficient.

| Specialist | Article |
|---|---|
| 32-bit / multilib | [32-bit package guidelines](https://wiki.archlinux.org/title/32-bit_package_guidelines) |
| .NET / CLR | [CLR package guidelines](https://wiki.archlinux.org/title/CLR_package_guidelines) |
| CMake | [CMake package guidelines](https://wiki.archlinux.org/title/CMake_package_guidelines) |
| Cross toolchains | [Cross-compiling tools package guidelines](https://wiki.archlinux.org/title/Cross-compiling_tools_package_guidelines) |
| DKMS | [DKMS package guidelines](https://wiki.archlinux.org/title/DKMS_package_guidelines) |
| Eclipse | [Eclipse package guidelines](https://wiki.archlinux.org/title/Eclipse_package_guidelines) |
| Electron | [Electron package guidelines](https://wiki.archlinux.org/title/Electron_package_guidelines) |
| Fonts | [Font packaging guidelines](https://wiki.archlinux.org/title/Font_packaging_guidelines) |
| Free Pascal | [Free Pascal package guidelines](https://wiki.archlinux.org/title/Free_Pascal_package_guidelines) |
| GNOME | [GNOME package guidelines](https://wiki.archlinux.org/title/GNOME_package_guidelines) |
| Go | [Go package guidelines](https://wiki.archlinux.org/title/Go_package_guidelines) |
| Haskell | [Haskell package guidelines](https://wiki.archlinux.org/title/Haskell_package_guidelines) |
| Java | [Java package guidelines](https://wiki.archlinux.org/title/Java_Package_Guidelines) |
| KDE | [KDE package guidelines](https://wiki.archlinux.org/title/KDE_package_guidelines) |
| Kernel modules | [Kernel module package guidelines](https://wiki.archlinux.org/title/Kernel_module_package_guidelines) |
| Lisp | [Lisp package guidelines](https://wiki.archlinux.org/title/Lisp_package_guidelines) |
| Meson | [Meson package guidelines](https://wiki.archlinux.org/title/Meson_package_guidelines) |
| MinGW | [MinGW package guidelines](https://wiki.archlinux.org/title/MinGW_package_guidelines) |
| Node.js | [Node.js package guidelines](https://wiki.archlinux.org/title/Node.js_package_guidelines) |
| Proprietary software | [Nonfree applications package guidelines](https://wiki.archlinux.org/title/Nonfree_applications_package_guidelines) |
| OCaml | [OCaml package guidelines](https://wiki.archlinux.org/title/OCaml_package_guidelines) |
| Perl | [Perl package guidelines](https://wiki.archlinux.org/title/Perl_package_guidelines) |
| PHP | [PHP package guidelines](https://wiki.archlinux.org/title/PHP_package_guidelines) |
| Python | [Python package guidelines](https://wiki.archlinux.org/title/Python_package_guidelines) |
| R | [R package guidelines](https://wiki.archlinux.org/title/R_package_guidelines) |
| Ruby | [Ruby package guidelines](https://wiki.archlinux.org/title/Ruby_package_guidelines) |
| Rust | [Rust package guidelines](https://wiki.archlinux.org/title/Rust_package_guidelines) |
| Security | [Security package guidelines](https://wiki.archlinux.org/title/Security_package_guidelines) |
| Shell scripts | [Shell package guidelines](https://wiki.archlinux.org/title/Shell_package_guidelines) |
| Version control sources | [VCS package guidelines](https://wiki.archlinux.org/title/VCS_package_guidelines) |
| Web applications | [Web application package guidelines](https://wiki.archlinux.org/title/Web_application_package_guidelines) |
| Wine | [Wine package guidelines](https://wiki.archlinux.org/title/Wine_package_guidelines) |

Some articles or anchors may be renamed. If a link fails, navigate from the current Arch package guidelines index rather than guessing a replacement URL.

## Official manuals to cross-check

ArchWiki explains workflows; installed man pages define the behavior of the version actually running on the user's machine.

- [PKGBUILD(5)](https://man.archlinux.org/man/PKGBUILD.5)
- [makepkg(8)](https://man.archlinux.org/man/makepkg.8)
- [makepkg.conf(5)](https://man.archlinux.org/man/makepkg.conf.5)
- [pacman(8)](https://man.archlinux.org/man/pacman.8)
- [pacman.conf(5)](https://man.archlinux.org/man/pacman.conf.5)
- [pkgctl(1)](https://man.archlinux.org/man/pkgctl.1)
- [pkgctl-build(1)](https://man.archlinux.org/man/pkgctl-build.1)
- [pkgctl-license(1)](https://man.archlinux.org/man/pkgctl-license.1)
- [pkgctl-license-setup(1)](https://man.archlinux.org/man/pkgctl-license-setup.1)
- [pkgctl-license-check(1)](https://man.archlinux.org/man/pkgctl-license-check.1)

## Research rules for agents

1. Start with the AUR article and submission guidelines for AUR-specific rules.
2. Load the relevant generic package article and specialist language/framework article.
3. Confirm exact CLI flags against the installed tool's man page or current upstream docs.
4. Use upstream project documentation to understand that project's build and runtime behavior; never infer all details from ArchWiki examples.
5. Record the date checked for policy or command behavior likely to change.
6. If sources disagree, prefer the current primary Arch documentation for Arch policy and the upstream project for its own release/build behavior. Explain unresolved conflicts.
7. Do not claim complete ArchWiki coverage for topics outside this AUR/package knowledge map.
