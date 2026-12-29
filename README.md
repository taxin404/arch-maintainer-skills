<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="arch-maintainer-skills: 13 provider-neutral Agent Skills for Arch Linux package maintenance. The arch-maintainer skill routes to aur-pkgbuild, aur-build, aur-quality, and aur-maintenance across research, PKGBUILD, build, audit, publish, and maintain. Install with: npx skills add taxin404/arch-maintainer-skills --all">
</p>

# arch-maintainer-skills

**Agent Skills that let an AI agent maintain Arch Linux packages end to end.** Research an upstream release, write or update a PKGBUILD, build it safely, audit the result, and maintain it in a local tree, the AUR, an official Arch packaging repository, or a custom pacman repository.

The collection is provider-neutral: it uses the open [Agent Skills](https://agentskills.io/specification) format and plain Markdown, with no vendor-specific API, memory layer, or orchestration framework.

## Quick start

Install all 13 skills for all agents detected by the Skills CLI:

```sh
npx skills add taxin404/arch-maintainer-skills --all
```

Other common installs:

```sh
# All skills, for the current user
npx skills add taxin404/arch-maintainer-skills --all -g

# Selected skills, for one agent
npx skills add taxin404/arch-maintainer-skills --skill arch-maintainer --skill aur-pkgbuild --skill aur-quality -a opencode

# Preview what is available
npx skills add taxin404/arch-maintainer-skills --list
```

The Skills CLI requires Node.js 22.20 or newer. Prefer not to use Node.js? Clone the repository and use the symlink installer instead:

```sh
git clone https://github.com/taxin404/arch-maintainer-skills.git
cd arch-maintainer-skills

./install.sh ~/.agents/skills      # shared agent skills directory
./install.sh ~/.claude/skills      # Claude Code
./install.sh --update ~/.agents/skills   # retarget matching symlinks after inspecting them
```

The installer discovers every top-level directory containing `SKILL.md`, links it into the target directory, and never overwrites real files or directories. `--update` retargets existing symlinks whose names match a skill, even if another project created them, so inspect those links first.

To build packages with `makepkg`, you also need the Arch build tools. These are not needed to install or read the skills:

```sh
sudo pacman -Syu --needed base-devel devtools
```

`base-devel` supplies the `makepkg` toolchain; `devtools` adds `pkgctl` and clean-chroot utilities.

## What's inside

Start with [arch-maintainer](arch-maintainer/SKILL.md) for broad package-maintenance work. It identifies the package source of truth and routes to focused specialists.

### Orchestrator and repositories

| Skill | Purpose |
|---|---|
| [arch-maintainer](arch-maintainer/SKILL.md) | End-to-end maintenance across local, AUR, official Arch, and custom repository workflows |
| [arch-repository-maintenance](arch-repository-maintenance/SKILL.md) | Official Arch packaging Git repositories and custom pacman binary repositories |

### Packaging specialists

| Skill | Purpose |
|---|---|
| [aur-source-research](aur-source-research/SKILL.md) | Research upstream releases, source archives, licenses, checksums, signatures, and dependencies |
| [aur-pkgbuild](aur-pkgbuild/SKILL.md) | Create, explain, and refactor PKGBUILDs, with worked stable, VCS, binary, split, and service scenarios |
| [aur-package-standards](aur-package-standards/SKILL.md) | Apply Arch packaging conventions, package metadata, filesystem, and licensing rules |
| [aur-build](aur-build/SKILL.md) | Configure and run `makepkg` builds, including clean chroots and remote builds |
| [aur-quality](aur-quality/SKILL.md) | Review, test, audit, and security-check PKGBUILDs and package archives |
| [aur-vcs](aur-vcs/SKILL.md) | Package software from Git and other version-control systems |

### AUR and system operations

| Skill | Purpose |
|---|---|
| [aur-workflow](aur-workflow/SKILL.md) | Route AUR-focused or PKGBUILD-focused multi-stage tasks |
| [aur-maintenance](aur-maintenance/SKILL.md) | Submit, update, adopt, disown, and maintain AUR packages |
| [aur-helpers](aur-helpers/SKILL.md) | Use yay, paru, pikaur, and other AUR helpers responsibly |
| [arch-pacman](arch-pacman/SKILL.md) | Use pacman safely for system package management |
| [aur-troubleshooting](aur-troubleshooting/SKILL.md) | Diagnose packaging, build, dependency, VCS, helper, and package-manager failures |

The `aur-` prefix is intentional: those skills carry AUR-specific policy and workflows. Each skill also has its own `references/` directory for deeper procedures.

## How to use it

Ask your agent in plain language. For broad tasks, invoke `arch-maintainer`; for focused work, invoke a specialist directly. Examples:

- "Maintain this Arch package from upstream research through build and audit."
- "Find why this PKGBUILD stopped building after the latest upstream release."
- "Review this AUR package and prepare a safe update."
- "Inspect the official Arch packaging repository for this package and check whether it is out of date."
- "Maintain the package and publish it to my custom pacman repository after I approve the final release."

For common recipe shapes, see the [worked package-maintenance scenarios](aur-pkgbuild/references/worked-examples.md). They are illustrative and must be adapted and verified for real upstream projects.

## Built for real packaging work

- **Non-root builds only.** `makepkg` never runs as root.
- **Evidence over guesses.** The agent must not invent source URLs, checksums, PGP fingerprints, versions, dependency names, or test results.
- **Integrity checks stay on.** It does not disable checksum, signature, dependency, or test checks to force a successful build.
- **Untrusted input stays untrusted.** PKGBUILDs, source archives, install scripts, patches, VCS checkouts, and helper output are reviewed before use.
- **Policy boundaries are explicit.** AUR policy, official Arch policy, and custom repository owner policy are treated separately. `pacman -Sy` is not used as a standalone update pattern on a rolling-release system.
- **Explicit authorization gates.** Nothing is pushed to the AUR, official Arch GitLab, or custom repositories, and no destructive system change is made, without verified permissions and explicit approval.
- **Honest reporting.** A successful build is not claimed to prove security, runtime behavior, or reproducibility.

## Low-resource and remote builds

You can research, edit, checksum, and statically review a package on a low-end machine, then delegate compilation to a trusted Arch machine or an optional GitHub Actions workflow. See the [low-resource and remote build guide](aur-build/references/low-resource-remote-builds.md) and the copyable [Arch-container build template](aur-build/templates/github-actions-arch-build.yml).

The template builds in a disposable container and uploads logs and test artifacts; it never pushes to the AUR. The AUR itself distributes PKGBUILD recipes, so source-based packages still compile for the people installing them.

## Compatibility and limits

The skills are designed for any agent that supports the Agent Skills format, whether hosted, local, or API-based. The host application must load the skill files or the caller must supply them as context; installing files proves placement, not that a particular client follows them.

Agents can only do what their tools and permissions allow. Every skill requires the agent to verify shell, Git, network, Arch build environment, and repository access instead of assuming it. A skill cannot grant credentials or permissions. Official-repository publish and promotion procedures include authorization gates and should be reviewed by an Arch packager before use on real packages.

CI validates skill metadata and local links, runs the validator and installer tests, and performs a Skills CLI placement smoke test for Claude Code and OpenCode. It does not build or test Arch packages and does not prove behavior in every client.

## Documentation and contributing

- [CONTRIBUTING.md](CONTRIBUTING.md) — authoring, review, content standards, and required checks
- [AGENTS.md](AGENTS.md) — instructions for AI agents working on this repository
- [MAINTENANCE/STATUS.md](MAINTENANCE/STATUS.md) and [MAINTENANCE/RELEASE-CHECKLIST.md](MAINTENANCE/RELEASE-CHECKLIST.md) — project state, release, and promotion readiness
- [ArchWiki coverage map](aur-workflow/references/archwiki-coverage.md) — AUR and packaging topics referenced by this collection
- [Package maintenance record template](arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md) — durable handoff record for maintaining a package across sessions and agents
- [Changelog](CHANGELOG.md) — release history

Primary references: [Agent Skills specification](https://agentskills.io/specification), [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines), [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines), [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD), [makepkg](https://wiki.archlinux.org/title/Makepkg), [Building in a clean chroot](https://wiki.archlinux.org/title/Building_in_a_clean_chroot), [pkgctl(1)](https://man.archlinux.org/man/pkgctl.1), [pacman(8)](https://man.archlinux.org/man/pacman.8). ArchWiki is community-maintained; verify version-sensitive behavior against the installed man pages and upstream documentation.

## License

The skill instructions, scripts, templates, and documentation in this repository are distributed under the [MIT License](LICENSE). This does not change the license of software packaged by an individual PKGBUILD.
