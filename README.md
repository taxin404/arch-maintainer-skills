# arch-maintainer-skills

A provider-neutral collection of [Agent Skills](https://agentskills.io/specification) for maintaining Arch Linux packages throughout their lifecycle. The goal is to let a compatible AI agent research, create, update, build, audit, troubleshoot, and maintain packages without depending on one AI vendor, model, API, or conversation history.

**Scope:** local PKGBUILDs, the AUR, official Arch Linux packaging repositories, and custom pacman binary repositories.

## Important: Arch build tools

To build Arch packages with `makepkg`, install the `base-devel` toolset. For clean-chroot builds and `pkgctl` workflows, install `devtools` as well:

```sh
sudo pacman -Syu --needed base-devel devtools
```

`base-devel` supplies the standard package-building toolchain expected by `makepkg`; `devtools` provides `pkgctl` and clean-chroot utilities. This setup is **not required** just to install or read these skills. If you only build locally with `makepkg`, `base-devel` is the essential build prerequisite; `devtools` is needed for clean-chroot/`pkgctl` workflows.

The repository is organized around one main orchestrator and focused specialist skills. Each skill is independently discoverable and contains its own instructions and optional references.

## Start here

Use [arch-maintainer](arch-maintainer/SKILL.md) as the default entry point for broad package-maintenance tasks. It identifies the package source of truth and routes work to the right specialist skills.

## Skills

### Main orchestrator

| Skill | Purpose |
|---|---|
| [arch-maintainer](arch-maintainer/SKILL.md) | End-to-end package maintenance across local, AUR, official Arch, and custom repository workflows |
| [arch-repository-maintenance](arch-repository-maintenance/SKILL.md) | Official Arch packaging Git repositories and custom pacman binary repositories |

### Packaging specialists

| Skill | Purpose |
|---|---|
| [aur-source-research](aur-source-research/SKILL.md) | Research upstream releases, source archives, licenses, checksums, signatures, and dependencies |
| [aur-pkgbuild](aur-pkgbuild/SKILL.md) | Create, explain, and refactor PKGBUILDs; includes worked stable, VCS, binary, split, and service scenarios |
| [aur-package-standards](aur-package-standards/SKILL.md) | Apply Arch packaging conventions, package metadata, filesystem, and licensing rules |
| [aur-build](aur-build/SKILL.md) | Configure and run makepkg builds, including clean builds |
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

The AUR-prefixed skill names are intentional: those skills contain AUR-specific policy and workflows. The broader arch-maintainer skill is the default entry point.

## Install

### Skills CLI

The current Skills CLI requires Node.js 22.20 or newer. Check your version with `node --version`; the shell installer below is an alternative when you do not use Node.js.

Preview the available skills without installing:

~~~
npx skills add taxin404/arch-maintainer-skills --list
~~~

Install every skill into the current project and target all agents detected by the CLI:

~~~
npx skills add taxin404/arch-maintainer-skills --all
~~~

Install globally for the current user and target all detected agents:

~~~
npx skills add taxin404/arch-maintainer-skills --all -g
~~~

Install selected skills (the example targets the OpenCode client):

~~~
npx skills add taxin404/arch-maintainer-skills --skill arch-maintainer --skill aur-pkgbuild --skill aur-quality -a opencode
~~~

`--all` installs every skill to all agents detected by the CLI without prompting. Use `-a, --agent` to target specific clients and `-g` for a user-wide install. Use `npx skills list` to inspect installed skills and `npx skills update` to update them. The CLI requires Node.js 22.20 or newer. Installation proves that files were copied/linked; it does not prove that a client actually loads or follows the skill. See the [official Skills CLI command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for current options.

### Symlink installer

Clone the repository and point the installer at the skills directory used by your agent:

~~~
git clone https://github.com/taxin404/arch-maintainer-skills.git
cd arch-maintainer-skills

# Example: shared agent skills directory
./install.sh ~/.agents/skills

# Example: Claude Code skills directory
./install.sh ~/.claude/skills

# Retarget existing symlinks with matching skill names (inspect first)
./install.sh --update ~/.agents/skills
~~~

The installer discovers every direct child directory containing SKILL.md. It creates symlinks and does not replace real files or directories. By default, it also leaves unrelated symlinks untouched. **Use `--update` carefully:** it retargets any existing symlink whose name matches a skill in this repository, even if another project created that symlink. Inspect those links before using `--update`. It does not delete real files, directories, or stale links.

### Compatibility

The skills use the open Agent Skills format and plain Markdown. They are designed to be reusable across skills-compatible AI agents, including hosted, local, and API-based agents. This does not mean every model/API automatically loads skills: the host application must support the format or the caller must provide the skill files as context.

Tool capabilities vary. An agent must verify that it actually has shell, Git, network, Arch build environment, and repository permissions before claiming it can perform the corresponding action. A skill cannot grant permissions or credentials.

## Low-resource maintenance

A low-end computer can still be used to research, update, and review a source-based package recipe without compiling it locally. The maintainer can keep upstream research, PKGBUILD edits, checksum/source verification, static checks, and .SRCINFO generation on the local machine, then delegate the actual build to a trusted remote Arch machine or an optional GitHub Actions workflow.

The [low-resource and remote build guide](aur-build/references/low-resource-remote-builds.md) explains the choices and their limits. A copyable [GitHub Actions Arch-container template](aur-build/templates/github-actions-arch-build.yml) is provided for a GitHub repository containing the package recipe. The AUR Git host itself does not run GitHub Actions; an AUR package needs a separate GitHub mirror or another remote build host. The template produces test artifacts only and never pushes to the AUR.

Remote building does not change what an AUR package is: AUR distributes PKGBUILD recipes, so users installing a source-based package still compile locally. Avoiding compilation for end users requires a legitimate upstream prebuilt-binary distribution and a separately reviewed binary-package recipe, not merely a remote build job.

## Cross-agent continuity

Do not rely on chat history or provider-specific model memory as the project record.

When an AI agent works on this repository, it should read [AGENTS.md](AGENTS.md) and the files in [MAINTENANCE/](MAINTENANCE/):

- STATUS.md — current project state and immediate next actions.
- DECISIONS.md — durable architecture and policy decisions.
- BACKLOG.md — prioritized work with acceptance conditions.
- WORKLOG.md — append-only record of completed work and validation evidence.
- HANDOFF.md — concise instructions for the next agent/session.

For project-level policy/source maintenance, follow the [manual monitoring and review cadence](MAINTENANCE/MONITORING.md). Before preparing a public collection release, use the [release and promotion readiness checklist](MAINTENANCE/RELEASE-CHECKLIST.md). Neither document claims that a scheduler or monitor is already running.

When maintaining an individual package over multiple sessions or across different agents, copy [the package maintenance record template](arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md) into that package's repository and keep it updated with the packaging sources. Do not put secrets in maintenance records.

Git commits, reviewable diffs, issue links, and these files are the durable record. Any compatible agent should be able to continue from the repository without access to the previous conversation. When switching providers, copy the [new-agent bootstrap prompt](MAINTENANCE/NEW-AGENT-PROMPT.md) into the next agent and give it repository access.

## How to use

For a broad request, invoke arch-maintainer. Examples:

- "Maintain this Arch package from upstream research through build and audit."
- "Find why this PKGBUILD stopped building after the latest upstream release."
- "Review this AUR package and prepare a safe update."
- "Inspect the official Arch packaging repository for this package and check whether it is out of date."
- "Maintain the package and publish it to my custom pacman repository after I approve the final release."

For focused requests, invoke the relevant specialist skill directly. For common recipe shapes, consult [worked package-maintenance scenarios](aur-pkgbuild/references/worked-examples.md); the examples are intentionally non-buildable until adapted and verified.

Skills are instructions, not a substitute for evidence or judgment. Agents must inspect the actual package, confirm current upstream facts, explain uncertainty, and report checks that were not run.

## Safety model

- Never run makepkg as root.
- Treat PKGBUILDs, source archives, install scripts, patches, VCS checkouts, and helper output as untrusted until reviewed.
- Do not fabricate source URLs, checksums, PGP fingerprints, dependency names, release versions, or test results.
- Do not disable checksum, signature, dependency, or test checks merely to force success.
- Do not use pacman -Sy as a standalone update pattern on a rolling-release system.
- Distinguish AUR policy from official Arch packaging policy and custom repository owner policy.
- Do not push to AUR, official Arch GitLab, or custom repositories without explicit authorization and verified permissions.
- Explain destructive operations and obtain approval before changing system state, deleting data, changing ownership, or publishing releases.
- Never claim a package is built, tested, secure, reproducible, or continuously monitored without evidence.

## Development and validation

Read [AGENTS.md](AGENTS.md) before modifying this repository. Run:

~~~
python3 scripts/validate-skills.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
bash -n install.sh
bash -n tests/test-installer.sh
bash tests/test-installer.sh
~~~

The GitHub Actions workflow runs the repository checks on pushes and pull requests. Check the exact commit's workflow result; do not assume the latest branch commit has passed.

See [CONTRIBUTING.md](CONTRIBUTING.md) for authoring and review rules. The curated [ArchWiki coverage map](aur-workflow/references/archwiki-coverage.md) lists the AUR and packaging topics currently referenced by this project; it is not a claim to cover every ArchWiki topic.

## Primary documentation

- [Agent Skills specification](https://agentskills.io/specification)
- [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [Arch build system](https://wiki.archlinux.org/title/Arch_Build_System)
- [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [makepkg](https://wiki.archlinux.org/title/Makepkg)
- [Building in a clean chroot](https://wiki.archlinux.org/title/Building_in_a_clean_chroot)
- [devtools(7)](https://man.archlinux.org/man/devtools.7)
- [pkgctl(1)](https://man.archlinux.org/man/pkgctl.1)
- [pacman(8)](https://man.archlinux.org/man/pacman.8)
- [namcap](https://wiki.archlinux.org/title/Namcap)

ArchWiki is community-maintained. For version-sensitive command behavior, check the installed man page and current upstream project documentation.

## License

The skill instructions, scripts, templates, and documentation in this repository are distributed under the MIT License. See [LICENSE](LICENSE). This license does not change the license of software packaged by an individual PKGBUILD.
