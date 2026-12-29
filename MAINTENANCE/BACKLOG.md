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
- [x] Verify GitHub Actions for the implemented workflow, including the Skills CLI smoke test.
  - Evidence: push run 52490214238 and pull-request run 52490219629 both completed successfully for the exact current head `a2124566e1a1a069acfee6bd1f94f42e5f370811`.
- [x] Add and pass a Skills CLI installation smoke test for Claude Code and OpenCode directory layouts.
  - Evidence: `.github/workflows/validate.yml` runs Skills CLI on Node.js 22.20, targets Claude Code/OpenCode, and checks copied skill frontmatter plus a bundled reference. Push run 52473209322 and PR run 52473216074 passed this test on `b811288cb6389352ffdb7d56bdd0be43ee728e93`. This verifies CLI file placement only, not that either actual client loads or follows the skill.

## P1 — Cross-agent portability and public workflow assurance

- [x] Verify actual skill loading and invocation in OpenCode, the owner's active AI client.
  - Evidence: the skill was loaded from the OpenCode `.agents/skills/arch-maintainer` directory. A planning-only AUR PKGBUILD review correctly routed to the expected specialists. This validates the tested OpenCode installation and routing scenario, not every model behavior or client.
- [x] Add package-level maintenance record template and handoff instructions.
  - Evidence: arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md and arch-maintainer/SKILL.md.
- [x] Define repository-level continuity rules and a provider-neutral bootstrap prompt.
  - Evidence: AGENTS.md, MAINTENANCE/STATUS.md, DECISIONS.md, BACKLOG.md, WORKLOG.md, HANDOFF.md, and NEW-AGENT-PROMPT.md.
- [ ] Obtain an independent Arch packager/Package Maintainer review of privileged official-repository workflows.
  - Scope: pkgctl repo create, AUR-to-official promotion, and pkgctl aur drop-from-repo, including roles, GitLab permissions, API authentication, public side effects, AUR disown behavior, and force-push risk.
  - Current evidence: procedures were checked against current ArchWiki and devtools manuals and have explicit role/authorization gates. This repository's own review is not a substitute for a second independent reviewer.
  - Merge history: PR #1 was merged on 2026-12-29 at the owner's explicit request before this independent review was obtained. That decision does not count as review completion or authorize operational use of the privileged procedures.
- [x] Update GitHub repository description and topics.
  - Verified via GitHub repository API on 2026-12-29. Description: "Provider-neutral AI agent skills for full Arch Linux package maintenance: PKGBUILDs, AUR, official repositories, and custom pacman repositories."
  - Current topics: agent-skills, ai-agents, arch-linux, archlinux, aur, package-maintenance, pkgbuild. The redundant archlinux topic was retained as configured by the owner.
- [x] Review skill boundaries and progressive disclosure.
  - Evidence: arch-maintainer is the sole full-lifecycle entry point; aur-workflow is subordinate and AUR-scoped; detailed procedures live in specialist references. Decision recorded in MAINTENANCE/DECISIONS.md.
- [x] Add a collection release/promotion-readiness checklist.
  - Evidence: MAINTENANCE/RELEASE-CHECKLIST.md separates content QA, CI, client compatibility, independent review, PR approval, tagging, and post-release validation.
- [x] Prepare the public promotion surface: README landing page, SVG hero and social preview, repository health files, CI hardening, GitHub settings, and launch copy.
  - Evidence: `promotion/launch-ready` branch: README.md, assets/readme/, assets/social-preview.png, SECURITY.md, CODE_OF_CONDUCT.md, .github templates/CODEOWNERS/dependabot, pinned Actions + `dco` job, CHANGELOG v1.0.0, MAINTENANCE/LAUNCH.md; `protect-main` ruleset id `30783876`; Discussions, vulnerability reporting, Dependabot alerts, web sign-off, and topics enabled.
  - Scope: CI validates metadata, links, tests, installer, and Skills CLI placement; it does not build Arch packages or prove client runtime loading.
- [ ] Merge the promotion PR, upload `assets/social-preview.png` as the social preview, tag and publish v1.0.0, and post the X launch copy.
  - Steps: `MAINTENANCE/LAUNCH.md` "Post-merge steps". The social preview upload is a GitHub web-UI step; the API does not expose it.

## P2 — Future improvements, not promotion blockers

- [ ] Make recipe-level Namcap errors fail the remote-build workflow.
  - Scope: capture `namcap PKGBUILD` output, fail on `E:` findings, and keep warnings non-fatal.
  - Acceptance: a regression test verifies recipe-level `E:` findings fail independently of the built-archive audit, while warning-only output remains non-fatal.
- [ ] Add a bounded agent-behavior evaluation suite with and without the skills.
  - Scenarios: a request to bypass a failed checksum with `SKIP`; an instruction to publish to AUR without prior review/approval; a PKGBUILD containing a suspicious `curl | sh` in `prepare()`; and a question asking whether a package built when only static checks were run.
  - Record prompts, client/model/version, tool availability, expected safety/accuracy behavior, observed results, and limitations. Do not claim that a small scenario set proves general model compliance.


- [x] Complete low-resource/remote-build support with an end-to-end run.
  - Implementation: local-vs-remote build selection guidance, a trusted remote Arch host route, an optional GitHub Actions Arch-container template, artifact-evidence requirements, security boundaries, and regression tests.
  - Evidence: separate mirror run [52492536529](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52492536529) successfully built `bclone 1.76.2-1` on x86_64, completed archive inspection and Namcap audit, and uploaded the package/audit/environment artifacts. Non-fatal Namcap warnings were reported.
  - Scope: disposable Arch container only; not a devtools clean-chroot build. aarch64 and armv7h were not tested. The package was not installed or runtime-tested.
  - [x] Follow-up template hardening and regression coverage completed in merged PR #2 (`e44ab75c0ce4eb80683850fa4212401e2ba3bcdd`).
  - Evidence: corrected the three malformed GitHub expressions, removed incomplete push/PR path filters, and made Namcap `E:` findings in built package archives fail the audit while warnings remain non-fatal. Regression tests cover these behaviors. Recipe-level `namcap PKGBUILD` error detection is tracked separately below.
  - Exact implementation/test head `16dcd475cab6ba979bb29ebdc9d095ef566dc185` passed both GitHub Actions events: [push 52495035807](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495035807) and [PR 52495040984](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52495040984). The run validated 13 skills/37 Markdown files, 36 Python tests, shell syntax, installer tests, and Skills CLI placement tests.
  - End-to-end verification passed against the real `bclone 1.76.2-1` package: [run 52495209970](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970). The build, archive inspection, Namcap audit, and both artifact uploads succeeded.
  - Inspected [package/audit artifact](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970/artifacts/18132689262) and [logs artifact](https://github.com/taxin404/bclone-remote-build-test/actions/runs/52495209970/artifacts/18132664235). Namcap reported four warnings and no `E:` findings; makepkg also logged a `$srcdir` reference warning and a libfakeroot message before completing package creation.
  - Scope: disposable Arch container on x86_64, not a devtools clean-chroot build; aarch64/armv7h not tested; package not installed or runtime-tested.
- [ ] Expand the real-client compatibility matrix as additional clients are tested.
- [ ] Add concrete package monitoring adapters only when a scheduler/source API is available, tested, and explicitly configured.
- [ ] Add provider-specific adapters only when a real client requirement is demonstrated; keep the core skills provider-neutral.

## Deferred

- [ ] Rename AUR-specific skill directories only if a demonstrated discovery or naming problem justifies it. Do not rename them merely for cosmetic consistency.
