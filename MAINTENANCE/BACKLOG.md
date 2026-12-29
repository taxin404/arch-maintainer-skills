# Project backlog

Keep tasks actionable and ordered. Mark an item complete only when its acceptance conditions are met. Add commit/CI evidence when closing implementation and validation tasks.

## P0 — Required before calling the overhaul ready for public promotion

- [x] Update README.md, CONTRIBUTING.md, and CHANGELOG.md to use the renamed repository and describe full Arch package maintenance.
  - Evidence: current feature branch; README documents the full skill map, prerequisites, install methods, client limitations, and governance references.
- [x] Audit every SKILL.md and reference for unsafe guidance, stale policy, conflicting instructions, command semantics, and local links.
  - Evidence: line-by-line review of all skill and reference files on 2026-12-29; the npm packaging example was tightened to prevent package-stage network access unless dependencies were deliberately staged in advance. GitHub Actions local-link validation must pass on the final commit.
  - Scope boundary: this is a repository-content audit against current primary Arch/Agent Skills documentation, not an independent approval by an Arch Package Maintainer.
- [x] Complete targeted fact/safety review of AUR maintenance, pacman, AUR helpers, source research, VCS, troubleshooting, quality, build guidance, archive-audit ordering, and official repository role/promotion gates.
  - Evidence: primary ArchWiki/man-page sources recorded in MAINTENANCE/WORKLOG.md; current package guideline, AUR submission rules, package maintainer criteria, PKGBUILD(5), makepkg(8), pkgctl repo create, pkgctl aur drop-from-repo, and pkgctl license manuals checked on 2026-12-29.
- [x] Review common build-system patterns and specialized package guidance.
  - Evidence: Autotools, CMake, Meson, Python PEP 517, Go, Rust, Node.js/npm, Java, Electron, .NET/Mono, DKMS, kernel modules, fonts, web apps, proprietary software, and security-sensitive packages reviewed and linked to current specialist guidance.
- [x] Add worked examples for stable source, VCS, prebuilt binary, split, and service packages.
  - Evidence: aur-pkgbuild/references/worked-examples.md. Examples are deliberately non-buildable: reserved .invalid URLs and explicit checksum placeholders; each scenario states what must be verified before use.
- [x] Add an evidence-backed monitoring process without claiming a monitor is running.
  - Evidence: MAINTENANCE/MONITORING.md defines manual source review and package review cadence, evidence capture, and the boundary between manual review and real automation. No scheduler or package monitor is configured.
- [ ] Verify GitHub Actions for the exact final branch head after all documentation and continuity updates.
  - Acceptance: push and pull-request workflows both complete successfully for the same latest commit; inspect job results, not just badges.

## P1 — Cross-agent portability and public workflow assurance

- [ ] Test installation and actual skill loading in at least two compatible AI clients.
  - Blocker: this environment has no installed agent clients and Node.js 22.16, below the Skills CLI's documented minimum of 22.20. File installation has not been confused with proof of client loading.
  - Acceptance: record CLI/client versions, exact install command, installation output, and observed loading of arch-maintainer plus a specialist skill in each client.
- [x] Add package-level maintenance record template and handoff instructions.
  - Evidence: arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md and arch-maintainer/SKILL.md.
- [x] Define repository-level continuity rules and a provider-neutral bootstrap prompt.
  - Evidence: AGENTS.md, MAINTENANCE/STATUS.md, DECISIONS.md, BACKLOG.md, WORKLOG.md, HANDOFF.md, and NEW-AGENT-PROMPT.md.
- [ ] Obtain an independent Arch packager/Package Maintainer review of privileged official-repository workflows.
  - Scope: pkgctl repo create, AUR-to-official promotion, and pkgctl aur drop-from-repo, including roles, GitLab permissions, API authentication, public side effects, AUR disown behavior, and force-push risk.
  - Current evidence: procedures were checked against current ArchWiki and devtools manuals and have explicit role/authorization gates. This repository's own review is not a substitute for a second independent reviewer.
- [ ] Update GitHub repository description and topics.
  - Manual GitHub action: repository Settings → General → Description and Topics; no repository-metadata write operation is available through the connected GitHub tool here.
  - Suggested description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
  - Suggested topics: agent-skills, arch-linux, package-maintenance, aur, pkgbuild, ai-agents.
- [x] Review skill boundaries and progressive disclosure.
  - Evidence: arch-maintainer is the sole full-lifecycle entry point; aur-workflow is subordinate and AUR-scoped; detailed procedures live in specialist references. Decision recorded in MAINTENANCE/DECISIONS.md.
- [x] Add a collection release/promotion-readiness checklist.
  - Evidence: MAINTENANCE/RELEASE-CHECKLIST.md separates content QA, CI, client compatibility, independent review, PR approval, tagging, and post-release validation.

## P2 — Future improvements, not promotion blockers

- [ ] Expand the real-client compatibility matrix as additional clients are tested.
- [ ] Add concrete package monitoring adapters only when a scheduler/source API is available, tested, and explicitly configured.
- [ ] Add provider-specific adapters only when a real client requirement is demonstrated; keep the core skills provider-neutral.

## Deferred

- [ ] Rename AUR-specific skill directories only if a demonstrated discovery or naming problem justifies it. Do not rename them merely for cosmetic consistency.
