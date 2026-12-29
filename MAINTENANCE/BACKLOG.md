# Project backlog

Keep tasks actionable and ordered. Mark an item complete only when its acceptance conditions are met. Add evidence/commit references when closing an item.

## P0 — Required before calling the overhaul complete

- [ ] Update README.md, CONTRIBUTING.md, and CHANGELOG.md to use the renamed repository and describe full Arch package maintenance.
  - Acceptance: no stale install/clone URLs or AUR-only project claims remain in current docs.
- [ ] Run scripts/validate-skills.py and the full Python/shell test suite on the latest branch head.
  - Acceptance: all checks pass and results are recorded with the commit SHA.
- [ ] Confirm GitHub Actions for the latest branch commit.
  - Acceptance: required workflow checks are completed and successful, or failures are documented and fixed.
- [ ] Audit every SKILL.md and reference for command correctness, obsolete policy, unsafe advice, conflicting instructions, and broken local links.
  - Acceptance: all findings are resolved or explicitly documented with severity and evidence.
- [ ] Review every build-system recipe against current Arch specialist package guidelines.
  - Acceptance: recipe examples are accurate, clearly conditional, and do not imply universal correctness.
- [ ] Review official repository and custom repository instructions against current devtools/pacman documentation.
  - Acceptance: exact command forms and release behavior have been checked against current manuals.

## P1 — Cross-agent portability and package lifecycle

- [ ] Test skill discovery/installation with more than one skills-compatible agent or CLI.
  - Acceptance: installation and skill loading are documented with observed results; unsupported clients are not claimed compatible.
- [ ] Add package-level maintenance record template and handoff instructions.
  - Acceptance: another agent can resume a package update using the record without the prior conversation.
- [ ] Define a security review checklist for untrusted PKGBUILDs, source archives, build scripts, and isolated builds.
  - Acceptance: review covers source retrieval, execution boundaries, build isolation, package scripts, signatures, and publication.
- [ ] Add an evidence-backed maintenance monitoring workflow.
  - Acceptance: only propose real schedules/CI integrations supported by a tested mechanism; otherwise document manual check cadence.
- [ ] Add practical example maintenance scenarios for stable source packages, VCS packages, -bin packages, split packages, and service packages.
  - Acceptance: each example is checked against current Arch guidance and has clearly marked illustrative values.

## P2 — Quality improvements

- [ ] Improve validator coverage for Agent Skills metadata and Markdown link forms without pretending to implement all YAML/Markdown.
- [ ] Add test fixtures for path traversal, symlink escapes, reference-style Markdown links, anchors, malformed frontmatter, and metadata types.
- [ ] Verify installer behavior and CLI syntax against current official Skills CLI documentation.
- [ ] Review skill boundaries and progressive disclosure to avoid duplicated or conflicting rules.
- [ ] Add a release checklist for publishing new versions of this skills collection.

## Deferred

- [ ] Rename AUR-specific skill directories only if a demonstrated discovery or naming problem justifies it. Do not rename them merely for cosmetic consistency.
- [ ] Add provider-specific adapters only when a concrete client requires them; keep the core instructions provider-neutral.
