# Project status

Last updated: 2026-12-29

## Project goal

Build a provider-neutral set of Agent Skills that enables AI agents to maintain Arch Linux packages across:
- Local PKGBUILDs.
- AUR packages.
- Official Arch Linux packaging repositories.
- Independently operated custom pacman repositories.

The project must work across skills-compatible agents and must not depend on one provider, chat history, API, model, or proprietary memory feature.

## Current development state

- Repository: taxin404/arch-maintainer-skills
- Active development branch: feat/aur-skills-v2-overhaul
- Pull request: #1, open as a draft at the last confirmed check.
- Main branch: do not modify or merge without explicit authorization.
- Current focus: finish the full content/security audit, broaden validator coverage, and verify cross-agent installation behavior.

## Current architecture

Main entry points:
- arch-maintainer: end-to-end coordinator and default entry point.
- arch-repository-maintenance: official Arch packaging repositories and custom pacman repositories.
- aur-workflow: AUR/local-PKGBUILD router, subordinate to arch-maintainer.

Specialist skills cover source research, PKGBUILD authoring, package standards, builds, quality review, AUR maintenance, VCS packaging, pacman, AUR helpers, troubleshooting, and official/custom repository maintenance.

Detailed references:
- aur-pkgbuild/references/build-systems.md: Autotools, CMake, Meson, PEP 517 Python, Go, Rust, Node.js/npm, Java.
- aur-pkgbuild/references/specialized-packages.md: Electron, modern .NET vs Mono, DKMS, precompiled kernel modules, fonts, web applications, proprietary/non-free applications, and security-sensitive packages.
- Other specialist references cover clean chroot builds, AUR policy/lifecycle, helper safety, packaging standards, audit playbooks, and VCS versioning.

## Cross-agent continuity

- AGENTS.md: provider-neutral instructions for any agent working in this repository.
- MAINTENANCE/STATUS.md: current project state.
- MAINTENANCE/DECISIONS.md: durable architecture and policy decisions.
- MAINTENANCE/BACKLOG.md: prioritized work and acceptance criteria.
- MAINTENANCE/WORKLOG.md: append-only record of changes and evidence.
- MAINTENANCE/HANDOFF.md: next-agent instructions.
- MAINTENANCE/NEW-AGENT-PROMPT.md: copy-paste bootstrap prompt for a different AI provider or session.
- arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md: package-level record bundled with the main skill.

## Completed in the current development pass

- Renamed the repository identity to arch-maintainer-skills; AUR-prefixed names remain where they describe AUR-specific capabilities.
- Added the arch-maintainer orchestrator and official/custom repository maintenance skill.
- Added provider-neutral repository instructions, durable state files, a provider-switch prompt, and a package-level continuity template.
- Updated README.md, CONTRIBUTING.md, CHANGELOG.md, the PR description, and main skill handoff guidance.
- Scoped aur-workflow as an AUR/local-PKGBUILD router below the broader arch-maintainer entry point.
- Hardened Agent Skills metadata validation to reject non-string YAML scalars; added regression tests. The parser remains a constrained YAML subset, not a full YAML parser.
- Expanded local Markdown link validation for inline links with balanced parentheses, angle-bracket paths, reference definitions, local file fragments, path traversal, symlink escapes, and inline/fenced code examples. Renderer-specific heading IDs are intentionally not validated.
- Audited build-system examples and linked dedicated specialist package guidance.
- Audited official Arch pkgctl clone/build/version/release behavior and custom repository signing instructions against current manuals.
- Added guarded workflows for authorized official package repository creation (pkgctl repo create --clone) and official-to-AUR retirement (pkgctl aur drop-from-repo), with explicit authorization and destructive side-effect warnings.
- Corrected VCS guidance: makepkg natively handles Bazaar, Git, Subversion, Fossil, and Mercurial; other VCS systems such as CVS/Darcs require an explicitly pinned manual checkout in prepare(). VCS selector examples are mutually exclusive alternatives.
- Corrected the Node.js npm tarball example to alias its source filename consistently and keep npm's cache under $srcdir.
- Clarified official Arch Developer vs Package Maintainer responsibilities, the distinction between package Git repositories and general Arch GitLab projects, and the guarded AUR-to-official promotion path.
- Updated AUR, pacman, and helper guidance for partial upgrades, AUR initial-clone branch handling, PKGBUILD evaluation safety, package-source licensing distinctions, and Aura v4.
- Updated package auditing to use safe, unprivileged bsdtar extraction defaults and added warnings against disabling libarchive path/symlink protections.
- Added explicit approval gates for makepkg --syncdeps (host dependency installation) and installing ShellCheck/namcap audit tools.
- Verified the Skills CLI command syntax and documented the current Node.js minimum requirement.
- Documented the Arch `devtools` prerequisite for `pkgctl` and clean-chroot workflows prominently near the top of README.md, before the skills/install instructions.
- Completed a targeted fact/safety audit of AUR maintenance, pacman operations, AUR helpers, source research, VCS guidance, troubleshooting, quality assurance, clean-chroot build instructions, and archive-audit ordering; corrected the findings listed in the latest worklog entries.

## Validation status

- The README and continuity update at commit `9c53f1f3bad503fa8ec0d21b257fc9c96cf8c901` passed both GitHub Actions runs: push 52467299098 and pull request 52467294152.

- Both GitHub Actions runs for commit db48d5e32d0b1172124c03b7a12dee3e92ef200f completed successfully. Those runs covered metadata/local-link validation, Python regression tests (including inline-code link exclusion), shell syntax, and installer behavior.
- Both runs for the official repository creation/retirement and AUR/VCS updates also completed successfully on their respective commits.
- Any commits made after db48d5 must be checked against their exact Actions results before making a current green-CI claim.
- No real Arch package was built, installed, or runtime-tested during this documentation/skill-authoring work.
- Cross-agent install/load behavior has not yet been demonstrated across multiple AI clients.

## Immediate next actions

1. Finish auditing every SKILL.md and reference for stale policy, unsafe commands, contradictions, and broken links.
2. Test skill discovery/installation in at least two compatible agent clients.
3. Add practical worked examples for stable source, VCS, binary, split, and service packages.
4. Update the GitHub repository description/topics manually in Settings → General; the current description still says AUR-focused.
5. Update this status, worklog, backlog, and handoff after each substantive task.

## Rules for the next agent

Read AGENTS.md and the MAINTENANCE files first. Do not rely on prior chat history. Work on the feature branch only. Do not merge PR #1, modify main, or publish a package/release without explicit authorization. Confirm actual Git state and current CI before making claims.
