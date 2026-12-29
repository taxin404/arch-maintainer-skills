# Work log

Append new entries at the top. Keep previous entries intact. Each entry should distinguish changes made from checks actually run.

## 2026-12-29 — Correct VCS coverage and add official repository lifecycle transitions

**Changes made:**
- Updated aur-vcs/SKILL.md and aur-vcs/references/versioning-and-maintenance.md to reflect the native makepkg VCS handlers: Bazaar, Git, Subversion, Fossil, and Mercurial.
- Clarified that other systems such as CVS and Darcs are not native PKGBUILD VCS source handlers and need a deliberate, pinned manual checkout in prepare(), with the required client in makedepends.
- Added Fossil to the VCS package suffix list, documented native selector differences, and clarified when a pinned Git source may use content-checksum verification rather than defaulting automatically to SKIP.
- Updated aur-workflow routing to mention Fossil and manual retrieval for non-native VCS clients.
- Added official Arch repository creation guidance using pkgctl repo create --clone pkgbase, including the required GitLab authentication and explicit role/authorization gate.
- Added the official-to-AUR retirement workflow using pkgctl aur drop-from-repo, documenting its default AUR disown behavior, --no-disown option, and destructive --force behavior.
- Corrected the AUR initial submission example to stage LICENSE or REUSE.toml according to which file exists; added a guard against overwriting an existing SSH key.
- Extended the Markdown validator to ignore links inside inline code spans and added regression coverage.

**Validation and evidence:**
- Both GitHub Actions runs for commit db48d5e32d0b1172124c03b7a12dee3e92ef200f completed successfully. The workflow covered metadata/local-link validation, all Python tests, shell syntax, and installer behavior.
- Both Actions runs for the official repo creation and retirement commits completed successfully at 4e96c1ace722bc36d8477f058e6204a74a6571a4 and dacd43ed4fa809976f166cb7337c8e36e140d02b.
- Both Actions runs for the AUR LICENSE/REUSE and VCS corrections completed successfully at 616c4e869bd76d6d706f32e89f183e01796f13d4 and 7ef22a1ad574795e5660ca66cdb7fb23635202eb.
- No real Arch package was built, installed, runtime-tested, or published.

**Remaining work:**
- Re-check exact command and permission semantics for pkgctl repo create and pkgctl aur drop-from-repo with current Arch project documentation before treating these workflows as fully audited.
- The full line-by-line audit of all skills/references remains open.
- Testing skill discovery/loading in a second AI client remains open.
- GitHub repository description/topics still need manual update.

**Next action:** Continue the full content/security audit; prioritize source/VCS correctness and the quality/build/installer execution boundaries, and keep the CI baseline tied to the exact branch head.

## 2026-12-29 — Harden package archive review and system-change gates

**Changes made:**
- Updated aur-quality/references/audit-playbook.md to state the libarchive extraction protections relied on by the audit: inspect archive listing first, extract as an unprivileged user into a fresh temporary directory, use bsdtar -xkf, keep default absolute-path/.. /symlink checks enabled, and never use -P or -U for untrusted package archives.
- Removed a duplicate/misleading pacman example that was labelled as a reinstall but repeated the normal full-upgrade install command.
- Updated aur-build/SKILL.md to make clear that makepkg --syncdeps can invoke pacman to install missing dependencies on the host and requires user approval before an agent triggers that system change.
- Updated aur-quality/SKILL.md to require approval before installing ShellCheck or namcap when they are not already available.
- Confirmed the installer tests check that default install preserves an unrelated symlink, while explicit --update retargets it; README and installer help warn that opt-in behavior can overwrite any conflicting symlink at a skill name.
- Added a manual backlog item for the GitHub repository description/topics, because the available GitHub integration exposes repository metadata reads but no repository-settings update operation.

**Sources checked:**
- Current Arch pkgctl-build(1) confirms -I/--install-to-chroot FILE and -i/--install-to-host MODE; --install-to-host modes are all and auto.
- Current makepkg(8) documents --printsrcinfo; instructions treat it as PKGBUILD evaluation and require prior review.
- Current Arch bsdtar(1) documents default protections against absolute paths, .. components, and symlink traversal, and warns that -P disables those protections.
- Current ArchWiki partial-upgrade guidance reiterates that package database refresh must be paired with a full system upgrade.

**Validation:**
- Both GitHub Actions runs for commit 155842a207402b7f84e2c23b8288ee94e456974d completed successfully.
- The later documentation changes produced a new current head; check the exact current SHA before claiming final green status. At the time this entry was written, the latest head was 6ecd6f418d1382ed36666c7af26caa8913ac3857 with Actions still running.
- No real package was built, installed, runtime-tested, or published.

**Remaining work:**
- The repository description/topics remain stale and require a manual GitHub Settings edit.
- The complete line-by-line audit and multi-client skill discovery testing remain open.

**Next action:** Verify CI for the newest commit, then continue the full skill audit and test compatibility in a second skills-aware client.

## 2026-12-29 — Expand Markdown link validation and regression coverage

**Changes made:**
- Replaced the simple inline-link regex with a small destination scanner supporting inline links/images, balanced parentheses in local paths, and angle-bracket destinations containing spaces.
- Added validation of reference-style Markdown link definitions such as [guide]: references/guide.md.
- Preserved URL fragment parsing while validating the underlying local file path. Heading IDs themselves are not validated because slug generation and explicit-anchor behavior vary between Markdown renderers.
- The validator continues to ignore fenced code examples, reject path escapes after resolving symlinks, and report missing local files.
- Added tests for valid/broken reference definitions, nested parentheses, angle-bracket paths with spaces, fragments, and symlink escapes.

**Validation:**
- Both GitHub Actions runs for commit 26ea9d8dd8913b5f128435c5e106c26bbb93dcc8 completed successfully.
- The workflow confirmed metadata and local-link validation, all Python regression tests, shell syntax checks, and installer behavior.
- The parser remains a deliberately constrained YAML subset and the link scanner is not a complete CommonMark parser.

**Remaining limitations:**
- Renderer-specific heading IDs are not verified.
- Some less common Markdown forms such as link references with unusual multiline formatting, complex title syntax, HTML-generated links, and autolinks are outside the checker’s scope. Those still require a compatible Markdown-aware lint tool or manual review.

**Next action:** Add malformed-frontmatter regression tests, then continue the content/security audit of the remaining skills and references.

## 2026-12-29 — Add specialist packaging decision guide and tighten edge cases

**Changes made:**
- Added aur-pkgbuild/references/specialized-packages.md covering Electron, modern .NET versus Mono/CLR, DKMS, precompiled kernel modules, fonts, web applications, proprietary/non-free applications, and security-sensitive packages.
- Linked the guide from aur-pkgbuild and aur-package-standards, and from the build-system reference.
- Corrected DKMS architecture guidance: a source-only DKMS package is normally arch=('any'); architecture-specific prebuilt helper payloads must be classified separately.
- Corrected non-free naming guidance: general AUR prebuilt alternatives commonly use -bin when upstream source is available, but the Arch nonfree guideline says not to use -bin when the proprietary source is unavailable.
- Updated aur-source-research and aur-maintenance to keep the non-free naming exception visible at package-model selection and AUR submission time.
- Fixed the Meson example to use source-first arch-meson arguments and the Meson --destdir install option; simplified the Go example caveats.
- Updated status, backlog, and handoff records for the expanded specialist coverage.

**Primary sources checked:**
- https://wiki.archlinux.org/title/Electron_package_guidelines
- https://wiki.archlinux.org/title/CLR_package_guidelines
- https://wiki.archlinux.org/title/DKMS_package_guidelines
- https://wiki.archlinux.org/title/Kernel_module_package_guidelines
- https://wiki.archlinux.org/title/Font_packaging_guidelines
- https://wiki.archlinux.org/title/Web_application_package_guidelines
- https://wiki.archlinux.org/title/Nonfree_applications_package_guidelines
- https://wiki.archlinux.org/title/Security_package_guidelines
- https://wiki.archlinux.org/title/Arch_package_guidelines
- https://learn.microsoft.com/en-us/dotnet/core/deploying/

**Validation:**
- Both GitHub Actions runs for commit 46b62961f70bb3f55a2cb256c662d0d120aad8b1 completed successfully.
- The specialized guide itself passed both repository workflow runs at commit c62473010eb0803b8009f60481f31ca336054ad0.
- Subsequent link, DKMS/non-free edge-case, and continuity updates have their own runs; verify the latest branch head before claiming green CI.
- No real package was built, installed, runtime-tested, or published.

**Remaining work:**
- The validator still checks only a limited subset of Markdown inline links; reference-style links, anchors, and nested parentheses need test coverage or an explicit documented limitation.
- The full line-by-line audit of all remaining skills/references is still open.
- Multi-client skills discovery and loading has not been tested.

**Next action:** Check current CI, then improve Markdown link validation and complete the remaining safety/content audit.

## 2026-12-29 — Audit build-system recipes and official repository workflows

**Scope reviewed:**
- Build-system examples in aur-pkgbuild/references/build-systems.md: CMake, Meson, PEP 517 Python, Go modules, Rust/Cargo, Node.js/npm, and Java.
- Official Arch packaging repository workflows in arch-repository-maintenance/SKILL.md.
- Custom pacman repository database/signing workflow in the same skill.

**Changes made:**
- CMake: added the CTest registration caveat and concrete guidance for staging FetchContent inputs and preventing undeclared configure/build downloads.
- Meson: clarified source/build directory order, used the canonical source-first arch-meson form, added the controlled subproject download step, and used the documented DESTDIR install option.
- Go: added optional module test handling and a package staging example; clarified that the command path and produced executable must match upstream.
- Rust: made the stable toolchain conditional so upstream toolchain files are respected; derived the Cargo fetch target from the active rustc; documented Cargo.lock requirements, cross-compilation, offline fetch/build behavior, tests, and a single-binary packaging example.
- Node.js: documented the official npm tarball/noextract pattern, isolated npm cache guidance, and the caveat that npm may fetch transitive dependencies or execute lifecycle scripts.
- Python and Java guidance were checked against the current Arch specialist pages; existing PEP 517 and Java filesystem guidance retained with clarifications.
- Official repository workflow: corrected clone/configure behavior, documented pkgctl version setup/check/upgrade and .nvchecker.toml requirements, clarified the --install-to-host MODE argument, and made the --db-update release behavior explicit.
- Custom repository workflow: distinguished signing package archives from signing the database and documented repo-add sidecar signature embedding/verification behavior.

**Primary sources checked:**
- https://wiki.archlinux.org/title/CMake_package_guidelines
- https://wiki.archlinux.org/title/Meson_package_guidelines
- https://wiki.archlinux.org/title/Python_package_guidelines
- https://wiki.archlinux.org/title/Go_package_guidelines
- https://wiki.archlinux.org/title/Rust_package_guidelines
- https://wiki.archlinux.org/title/Node.js_package_guidelines
- https://wiki.archlinux.org/title/Java_Package_Guidelines
- https://man.archlinux.org/man/pkgctl-repo-clone.1
- https://man.archlinux.org/man/pkgctl-repo-configure.1
- https://man.archlinux.org/man/pkgctl-build.1
- https://man.archlinux.org/man/pkgctl-release.1
- https://man.archlinux.org/man/pkgctl-version.1
- https://man.archlinux.org/man/pkgctl-version-check.1
- https://man.archlinux.org/man/pkgctl-version-setup.1
- https://man.archlinux.org/man/pkgctl-version-upgrade.1
- https://man.archlinux.org/man/makepkg.8
- https://man.archlinux.org/man/repo-add.8

**Validation:**
- GitHub Actions for commits 87a10f7a14984382157b77116bedb91f97273868, a6003612089afb2c51f5eeeaa887828f63230b44, and f0b7def85bf204077c8cc3c48d86d48c8189cfd9 completed successfully.
- The official repository skill update at 6c4f28c81254461b99a8527a731307f7c0ebac86 also had both workflow runs complete successfully.
- The latest Go package example and subsequent continuity updates have their own latest-commit Actions run pending at the time this entry was written.
- No actual PKGBUILD was built, installed, runtime-tested, or published in this documentation audit.

**Remaining work:**
- Audit the remaining skills and reference files for stale policy, unsafe examples, incorrect commands, and contradictions.
- Check the remaining specialized package topics, especially Electron, .NET, DKMS, kernel modules, web applications, fonts, and proprietary software.
- Verify skill discovery/install behavior in more than one compatible agent/client.

**Next action:** Confirm CI for the exact current branch head, then continue with the remaining specialist topics and the AUR/pacman/quality/maintenance skill audits.

## 2026-12-29 — Harden Agent Skills metadata validation

**Changes made:**
- Updated scripts/validate-skills.py to reject plain YAML null, boolean, and numeric scalars where Agent Skills requires strings.
- Enforced string-valued entries inside the optional metadata mapping.
- Made metadata: {} the explicit representation for an empty map; bare metadata: is no longer silently treated as an empty mapping.
- Added regression tests for integer/float metadata values, null values, quoted numeric strings, and explicit/implicit empty mappings.

**Validation and evidence:**
- Two intermediate commits failed the validator test job because the newly added test fixtures contained escaped newline text instead of actual YAML line breaks. The fixture strings were corrected; this is recorded rather than hidden.
- Both GitHub Actions runs for commit 0d51f6831aa1fcf4b0e0f269de8d76282ca277ea completed successfully.
- In those runs, skill metadata/local-link validation, Python tests, shell syntax checks, and installer behavior all passed.
- The metadata parser remains a deliberately constrained YAML subset, not a complete YAML implementation. It rejects unsupported syntax rather than claiming full YAML compatibility.
- No actual Arch package was built, installed, runtime-tested, or published.

**Next action:** Continue the P0 audit of all skill/reference instructions, starting with language-specific build recipes and safety-sensitive packaging operations.

## 2026-12-29 — Add copy-paste bootstrap for switching AI providers

**Changes made:**
- Added MAINTENANCE/NEW-AGENT-PROMPT.md, a provider-neutral prompt that tells a new agent what to read, how to verify the live branch/PR/CI, which backlog task to continue, and how to record its work.
- Linked the bootstrap prompt from README.md and the repository agent instructions.
- Recorded the provider-switch decision and updated project status/backlog.

**Validation:**
- The prompt is plain Markdown and does not depend on any AI provider or proprietary memory feature.
- Changes at this point still require CI for their final branch head.
- No real package build or publication was performed.

**Next action:** Verify CI for the latest commit and continue the unfinished technical audit.

## 2026-12-29 — Fix handoff portability and clarify skill routing

**Changes made:**
- Moved the package maintenance record into arch-maintainer/references/ so the template is installed with the main skill instead of being stranded in the repository root.
- Updated all live documentation and continuity links to the bundled template path.
- Scoped aur-workflow explicitly to AUR and local PKGBUILD workflows; arch-maintainer is now the broad all-repository entry point.
- Corrected the Rust packaging example so cargo fetch derives the actual build host target triple rather than leaving host-tuple as a copyable placeholder.
- Added a durable decision explaining why skill-required resources belong inside the owning skill directory.

**Validation and evidence:**
- An intermediate commit failed the local-link validator while the template was being moved and references were being updated in separate commits. The failure was transient and the next completed branch revision fixed the references.
- Both GitHub Actions runs for commit aa5ea17b794dcae5a372e5fbc51f7151dce6a211 completed successfully. All four validation steps succeeded: metadata/local links, Python tests, shell syntax, and installer behavior.
- Current branch changes after aa5ea17 still require their own Actions result before being called green.
- Consulted current Arch Rust and Python package guidelines. The Rust target tuple placeholder was clarified; the example remains conditional and must be adapted for cross-compilation or upstream-specific toolchains.
- No actual package was built or published.

**Next action:** Verify CI for the newest commit, then continue the broad factual/security audit of the existing skill instructions.

## 2026-12-29 — Expand scope and add cross-agent continuity

**Goal:** Make the project a complete, provider-neutral Arch package-maintenance toolkit that a different AI agent can continue working on.

**Repository state checked:**
- Repository successfully renamed to taxin404/arch-maintainer-skills.
- Development branch: feat/aur-skills-v2-overhaul.
- Pull request #1 remained open and in draft state at the time checked.
- No changes made to main.

**Changes made:**
- Added arch-maintainer/SKILL.md as the full-lifecycle coordinator.
- Added arch-repository-maintenance/SKILL.md for official Arch packaging repositories and custom pacman repositories.
- Added AGENTS.md with provider-neutral working and continuity rules.
- Added MAINTENANCE/STATUS.md, DECISIONS.md, and this append-only WORKLOG.md.

**Validation and evidence:**
- Verified the renamed repository and branch pull request through GitHub.
- Verified that the Agent Skills format permits portable skill directories with SKILL.md, references, scripts, and assets.
- Consulted current Arch devtools/pkgctl man pages for repository cloning, clean-chroot builds, version checking, and release behavior.
- The new skill content has not yet completed the repository validator/CI run at the time of this entry.
- No real PKGBUILD was built, installed, or runtime-tested as part of this documentation work.

**Remaining work:**
- Add MAINTENANCE/HANDOFF.md and MAINTENANCE/BACKLOG.md.
- Add a package-level maintenance record template.
- Update README, CONTRIBUTING, and CHANGELOG for the new repository name and project scope.
- Re-run validator, tests, installer tests, and current-branch CI.
- Continue factual review of every skill and reference.

**Next concrete action:** Finish the continuity files and package maintenance template, then update the public-facing project documentation.
