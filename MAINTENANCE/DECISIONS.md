# Architecture and maintenance decisions

## 2026-12-29 — Enforce string types in Agent Skills metadata

**Decision:** The repository validator rejects YAML booleans, nulls, and numbers where the Agent Skills format requires strings, including values inside metadata.

**Reason:** A constrained parser must not silently reinterpret typed YAML values as strings and report invalid metadata as valid.

**Consequences:** The validator intentionally supports a documented YAML subset and rejects unsupported syntax. A complete YAML parser may be considered later, but must not be simulated by permissive heuristics.


## 2026-12-29 — Provide a provider-neutral agent bootstrap prompt

**Decision:** Maintain a copy-paste bootstrap prompt in MAINTENANCE/NEW-AGENT-PROMPT.md.

**Reason:** The user may move work between AI providers, models, local agents, or API-based agents. The next agent should be able to resume without a long manual explanation.

**Consequences:** The prompt points to repository-owned state, but requires the receiving agent to verify the current branch, commit, PR, and CI instead of trusting stale state embedded in the prompt.


## 2026-12-29 — Bundle operational templates with the skill that uses them

**Decision:** Package-level continuity templates live under arch-maintainer/references/ instead of only in a repository-root templates directory.

**Reason:** Skills CLIs commonly install skill directories rather than arbitrary repository-root folders. A template required by arch-maintainer must travel with that skill when it is installed independently.

**Consequences:** Keep reusable skill resources inside the owning skill directory. Repository-level governance files remain at the root because they govern contributors working on this repository, not end users installing one skill.


## 2026-12-29 — Support low-resource package maintenance without local compilation

**Decision:** Separate package research/recipe maintenance from compilation. Keep static review and source verification possible on a low-resource workstation, and allow the build stage to run on a trusted remote Arch machine or an optional GitHub-hosted Arch container workflow.

**Reason:** Maintainers should not need a powerful local computer merely to maintain a source-based PKGBUILD. Build evidence can be produced on a different machine without changing the AUR's source-recipe distribution model.

**Consequences:** Remote builds are opt-in and must record the exact source commit, architecture, environment, logs, and artifacts. An Arch container build must not be described as a devtools clean-chroot build. GitHub Actions is an optional adapter, not a dependency. The workflow receives no publishing credentials and never pushes to the AUR. Arch's build.archlinux.org offload service is documented only for Developers/Package Maintainers with the required staff access. A successful remote build does not establish functional correctness or reproducibility.

This file records durable project decisions. Add new entries; do not silently rewrite old decisions. If a decision is superseded, add a new entry that links to the previous one and explains why.

## 2026-12-29 — Project scope is full Arch package maintenance

**Decision:** The toolkit covers local PKGBUILDs, AUR packages, official Arch packaging repositories, and custom pacman binary repositories.

**Reason:** An AI agent should be able to maintain a package throughout its lifecycle, not only help with AUR recipes.

**Consequences:** Keep AUR-specific skills for AUR policy and publishing, and add separate guidance for official Arch and custom repository workflows. Never conflate their permissions, publication processes, or rules.

## 2026-12-29 — Provider-neutral by design

**Decision:** Skills and project workflows must not depend on a specific AI company, model, API, memory feature, or orchestration framework.

**Reason:** The user may switch between hosted agents, local agents, and API-based agents as tools and models change.

**Consequences:** Use the open Agent Skills directory format, Markdown, portable scripts, ordinary Git history, and repository-owned state files. Treat optional vendor-specific instructions as adapters, never as the source of truth.

## 2026-12-29 — Git repository is the durable project memory

**Decision:** Project intent, current status, technical decisions, completed work, backlog, and next handoff are kept in version-controlled files under MAINTENANCE/.

**Reason:** Conversation history and model memory do not reliably transfer between providers or sessions.

**Consequences:** Every substantive agent session must update the worklog, status, backlog, and handoff. Secrets must never be recorded.

## 2026-12-29 — Public README is a landing page; continuity stays in project docs

**Decision:** `README.md` stays user-facing and concise (hero, install, skill catalog, safety, limits, links). Detailed contributor, agent-continuity, and maintenance procedure material lives in `CONTRIBUTING.md`, `AGENTS.md`, and `MAINTENANCE/`.

**Reason:** The README is the first screen for a public launch; internal maintenance instructions obscure the value and the install path.

**Consequences:** Keep README claims accurate and link to the detailed docs. Update README when install steps or user-facing scope change.

## 2026-12-29 — Protect main with a PR-only ruleset and public-repo settings

**Decision:** `main` requires a pull request with checks `validate` and `dco` (squash merge only, branches not required up to date, no bypass actors). Discussions, private vulnerability reporting, Dependabot alerts, and web-commit sign-off are enabled.

**Reason:** A public launch should not allow unreviewed or unsigned-off commits to `main`, and contributors need private security and discussion channels.

**Consequences:** Use topic branches and pull requests for future changes, including owner changes. Social preview upload remains a manual web-UI step because GitHub's API does not expose it.

## 2026-12-29 — Evidence-gated claims

**Decision:** Report research, static review, build, archive audit, functional test, and publication as separate validation levels.

**Reason:** A successful lower-level check does not prove a higher-level property.

**Consequences:** Record exact commands, environment, outcomes, and checks not run. Never invent test results or claim continuous monitoring without an installed and verified mechanism.

## 2026-12-29 — Remote publication requires explicit authorization

**Decision:** No AUR push, official Arch release, custom repository publication, ownership transition, or public issue action is performed without explicit authorization.

**Reason:** These operations alter public/shared resources and may require roles or credentials the agent does not possess.

**Consequences:** Agents can research, prepare, review, and build locally, then stop at the publication gate.


## 2026-12-29 — Distinguish native makepkg VCS handlers from manual VCS retrieval

**Decision:** VCS skills list only the handlers supported natively by makepkg as native source types: Bazaar, Git, Subversion, Fossil, and Mercurial. Other systems such as CVS and Darcs require explicit manual retrieval in prepare().

**Reason:** An AI agent must not invent unsupported source protocols and assume makepkg can retrieve them.

**Consequences:** Manual VCS retrieval must declare its client dependency, pin a revision/tag or immutable source state, document verification, and avoid undeclared downloads in build/package stages.

## 2026-12-29 — Treat official repository creation and retirement as privileged transitions

**Decision:** pkgctl repo create and pkgctl aur drop-from-repo are explicit public lifecycle operations, not routine package commands.

**Reason:** They create public GitLab projects, push to the AUR, disown an AUR package, or remove an official package. The operations require the correct maintainer roles and can affect public package availability.

**Consequences:** Confirm role, target, and exact effects, then obtain explicit user authorization before execution. Never use force-push options as a generic conflict fix.


## 2026-12-29 — Separate official package promotion from ordinary package build success

**Decision:** A successful AUR build does not imply official repository eligibility or acceptance. Promotion is a distinct maintainer decision that requires the correct Arch staff role, package policy/source licensing compliance, no official duplicate, and the target project's contribution process.

**Reason:** Official repositories have different governance, review, and access rules from the AUR.

**Consequences:** Agents may prepare evidence and local changes, but must not imply that an AUR package can self-promote. Official GitLab project creation and AUR/offical transitions remain authorization-gated.


## 2026-12-29 — Keep orchestrators thin and publish worked patterns as references

**Decision:** \`arch-maintainer\` remains the sole default full-lifecycle orchestrator; \`aur-workflow\` remains a subordinate AUR/local-PKGBUILD router. Specialist \`SKILL.md\` files give concise activation and execution guidance, while longer procedures and worked examples live in their owning \`references/\` directories.

**Reason:** Repeating entire workflows across entry points creates policy drift and makes independent skill installation harder to reason about. Critical safety gates may be repeated at the action boundary, but detailed procedures should have one maintained home.

**Consequences:** Add cross-links instead of copying full reference material. Keep repository-wide monitoring/release governance under \`MAINTENANCE/\`, not inside package-user skills. Mark hypothetical package examples visibly and never present placeholder sources or checksums as buildable inputs.
