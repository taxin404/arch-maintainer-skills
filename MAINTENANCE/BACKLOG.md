# Project backlog

Keep tasks actionable and ordered. Mark an item complete only when its acceptance conditions are met. Add evidence/commit references when closing an item.

## P0 — Required before calling the overhaul complete

- [x] Update README.md, CONTRIBUTING.md, and CHANGELOG.md to use the renamed repository and describe full Arch package maintenance.
  - Evidence: updated on feat/aur-skills-v2-overhaul; verify current branch head for the final commit.
- [x] Run the repository validator, Python tests, shell syntax checks, and installer tests on a recent branch head.
  - Evidence: both GitHub Actions runs for commit 26ea9d8dd8913b5f128435c5e106c26bbb93dcc8 passed all validation steps. Re-run after subsequent changes.
- [x] Confirm GitHub Actions for that exact branch commit.
  - Evidence: Actions run IDs 52464013626 and 52464017601 completed successfully for 26ea9d8dd8913b5f128435c5e106c26bbb93dcc8. Recheck the latest head after later changes.
- [ ] Audit every SKILL.md and reference for command correctness, obsolete policy, unsafe advice, conflicting instructions, and broken local links.
  - Acceptance: all findings are resolved or explicitly documented with severity and evidence.
- [x] Complete a targeted factual/safety pass over AUR maintenance, pacman, AUR helpers, source research, VCS, troubleshooting, quality, build guidance, archive-audit ordering, and linked references.
  - Evidence: current AUR submission guidance, PKGBUILD(5), makepkg(8), pacman(8), devtools/pkgctl documentation, Aura v4 guide, paccache(8), namcap(1), and ldd(1) checked on 2026-12-29; corrections and limitations recorded in MAINTENANCE/WORKLOG.md.
- [x] Review the build-system examples in aur-pkgbuild/references/build-systems.md against current Arch specialist package guidelines.
  - Evidence: Autotools, CMake, Meson, PEP 517 Python, Go, Rust, Node.js/npm, and Java examples were reviewed and their limitations documented. The guide explicitly routes specialized package classes to a separate decision guide.
- [x] Review official repository and custom repository instructions against current devtools/pacman documentation.
  - Evidence: current devtools(7), pkgctl(1), pkgctl-repo(1), pkgctl-repo-clone(1), pkgctl-build(1), pkgctl-release(1), pkgctl-version-check(1), and repo-add(8) documentation was consulted. Recheck version-sensitive options before execution.

## P1 — Cross-agent portability and package lifecycle

- [ ] Test skill discovery/installation with more than one skills-compatible agent or CLI.
  - Acceptance: installation and skill loading are documented with observed results; unsupported clients are not claimed compatible.
- [x] Add package-level maintenance record template and handoff instructions.
  - Evidence: arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md and arch-maintainer/SKILL.md. The template is bundled inside the skill so it is available when that skill is installed alone.
- [x] Define repository-level continuity rules for AI agents.
  - Evidence: AGENTS.md and MAINTENANCE/STATUS.md, DECISIONS.md, BACKLOG.md, WORKLOG.md, HANDOFF.md.
- [x] Add a provider-neutral bootstrap prompt for switching AI agents.
  - Evidence: MAINTENANCE/NEW-AGENT-PROMPT.md; it directs the next agent to verify live repository state.
- [ ] Add an evidence-backed maintenance monitoring workflow.
  - Acceptance: only propose real schedules/CI integrations supported by a tested mechanism; otherwise document manual check cadence.
- [ ] Add practical example maintenance scenarios for stable source packages, VCS packages, -bin packages, split packages, and service packages.
  - Acceptance: each example is checked against current Arch guidance and has clearly marked illustrative values.

## P2 — Quality improvements

- [x] Enforce Agent Skills metadata string types, including rejection of unquoted null/boolean/numeric values and invalid empty metadata mappings.
  - Evidence: scripts/validate-skills.py and tests/test_validator.py; GitHub Actions passed for commit 0d51f6831aa1fcf4b0e0f269de8d76282ca277ea.
- [x] Add a specialized package decision guide for high-risk/commonly mishandled package types.
  - Evidence: aur-pkgbuild/references/specialized-packages.md covers Electron, modern .NET vs Mono, DKMS, precompiled kernel modules, fonts, web apps, non-free software, and security-sensitive packages; linked from core packaging skills.
- [x] Improve validator coverage for common Markdown link destinations without pretending to implement all CommonMark.
  - Evidence: inline links with balanced parentheses, angle destinations, reference definitions, local path/fragment resolution, traversal and symlink escapes; inline/fenced code are ignored. Heading slug IDs are not validated because renderers differ.
- [x] Add regression tests for reference-style links, nested parentheses, angle paths with spaces, fragments, traversal/symlink escapes, inline/fenced code, malformed/unterminated frontmatter, and metadata types.
  - Evidence: both GitHub Actions runs for commit db48d5e32d0b1172124c03b7a12dee3e92ef200f passed.
- [x] Document the Arch `devtools` prerequisite for `pkgctl` and clean-chroot workflows.
  - Evidence: README.md; current devtools(7) and pkgctl(1) documentation.

- [x] Verify Skills CLI command syntax and Node.js prerequisite against the current official CLI documentation.
  - Evidence: README.md records --all, --skill, -g/--global, list/update commands, and Node.js >=22.20; this verifies documented syntax, not installation in every agent client.
- [ ] Review skill boundaries and progressive disclosure to avoid duplicated or conflicting rules.
- [ ] Complete independent review of pkgctl repo creation and pkgctl aur drop-from-repo authorization/side-effects before treating these public transition workflows as production-ready.
  - Progress: role gates are now explicit (Package Maintainer for `extra`, Developer for `core`, plus actual project permission and AUR write access); full authorization/side-effect review remains open.
- [ ] Update GitHub repository description and topics to match the full Arch package-maintenance scope.
  - Manual GitHub action: Settings → General → Description. Suggested description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
  - Suggested topics: agent-skills, arch-linux, package-maintenance, aur, pkgbuild, ai-agents.
- [ ] Finish the complete factual/security audit of AUR maintenance, pacman, AUR helpers, source research, VCS, troubleshooting, quality, and installer guidance; the recent changes are targeted corrections, not a full line-by-line approval.
- [ ] Review official repository creation, AUR-to-official promotion, and official-to-AUR retirement steps with a second independent reviewer/current devtools source audit before treating those workflows as publication-ready.
- [ ] Add a release checklist for publishing new versions of this skills collection.

## Deferred

- [ ] Rename AUR-specific skill directories only if a demonstrated discovery or naming problem justifies it. Do not rename them merely for cosmetic consistency.
- [ ] Add provider-specific adapters only when a concrete client requires them; keep the core instructions provider-neutral.
