# aur-skills

A practical, agent-agnostic skill collection for **Arch Linux packaging, AUR maintenance, pacman, and AUR helpers**.

Each top-level skill is independently installable and follows the [Agent Skills specification](https://agentskills.io/specification). The collection favors verified Arch guidance, safe defaults, reproducible workflows, and explicit uncertainty over invented packaging facts. Its [ArchWiki coverage map](aur-workflow/references/archwiki-coverage.md) inventories the AUR core articles and the specialist topics currently linked by Arch's package-guidelines index.

## Skills

| Skill | Use it for |
|---|---|
| [aur-workflow](aur-workflow/SKILL.md) | Route an end-to-end Arch/AUR task to the right specialist skill |
| [aur-source-research](aur-source-research/SKILL.md) | Research upstream releases, source archives, licenses, checksums, and dependencies |
| [aur-pkgbuild](aur-pkgbuild/SKILL.md) | Create and modify PKGBUILDs |
| [aur-package-standards](aur-package-standards/SKILL.md) | Apply Arch packaging conventions and AUR submission policy |
| [aur-build](aur-build/SKILL.md) | Configure and run makepkg builds, including clean builds |
| [aur-quality](aur-quality/SKILL.md) | Review, test, audit, and security-check PKGBUILDs and package archives |
| [aur-maintenance](aur-maintenance/SKILL.md) | Submit, update, adopt, and maintain AUR packages |
| [aur-vcs](aur-vcs/SKILL.md) | Package software from Git and other version-control systems |
| [aur-troubleshooting](aur-troubleshooting/SKILL.md) | Diagnose packaging, build, dependency, and package-manager failures |
| [arch-pacman](arch-pacman/SKILL.md) | Use pacman safely for system package management |
| [aur-helpers](aur-helpers/SKILL.md) | Use yay, paru, pikaur, and other AUR helpers responsibly |

## Install

### Install with the Skills CLI

Install all skills into the current project:

```sh
npx skills add taxin404/aur-skills --all
```

Install globally for the current user:

```sh
npx skills add taxin404/aur-skills --all -g
```

Install selected skills only:

```sh
npx skills add taxin404/aur-skills --skill aur-pkgbuild --skill aur-quality
```

The CLI can discover the individual top-level skills in this repository. Use `npx skills list` to inspect installed skills and `npx skills update` to update them.

### Install with symlinks

Clone the repository, then point the installer at the skills directory used by your agent:

```sh
git clone https://github.com/taxin404/aur-skills.git
cd aur-skills

# Example: Codex / shared agent skills directory
./install.sh ~/.agents/skills

# Example: Claude Code
./install.sh ~/.claude/skills

# Refresh symlinks managed in that target directory
./install.sh --update ~/.agents/skills
```

The installer discovers every direct child directory containing `SKILL.md`; there is no separate list to keep in sync. It creates symlinks and does not replace real files or directories. `--update` only retargets existing symlinks; it still leaves real paths untouched. It does not delete stale links or files.

### Migration from the original skill names

The redesigned collection renames several skills. The installer intentionally never deletes existing files, directories, or unrelated symlinks, so a previous installation may leave stale links behind. Before reinstalling, inspect old links in your agent's skills directory and remove only those that point to the old aur-skills checkout.

| Previous name | New name |
|---|---|
| `aur-guides` | `aur-workflow` |
| `aur-audit` | `aur-quality` |
| `aur-makepkg` | `aur-build` |
| `aur-package-guidelines` | `aur-package-standards` |
| `aur-pacman` | `arch-pacman` |
| `aur-submission` | `aur-maintenance` |
| `aur-vcs-packages` | `aur-vcs` |

For example, inspect a link before removing it:

```sh
ls -l ~/.agents/skills/aur-guides
readlink ~/.agents/skills/aur-guides
```

Do not remove a real directory or a symlink owned by another project. After cleaning up only confirmed stale links, run the installer again. Skills CLI users should install the new names from the repository; their existing lockfile may still refer to the previous skill names.

## How to use the collection

Start with `aur-workflow` for broad or multi-stage tasks. For a focused request, invoke the relevant skill directly. Examples:

- "Use aur-source-research to identify the correct upstream release archive and verify its checksum."
- "Use aur-pkgbuild to write a PKGBUILD for this project."
- "Use aur-quality to review this PKGBUILD and the built package."
- "Use aur-maintenance to prepare an AUR update and regenerate .SRCINFO."
- "Use aur-troubleshooting to diagnose this makepkg failure."

Skills are instructions, not a substitute for judgment. Agents should inspect the actual project, confirm current upstream facts, and explain any checks they could not run.

## Safety model

- Never run `makepkg` as root.
- Treat PKGBUILDs, source archives, install scripts, patches, and helper output as untrusted until reviewed.
- Do not fabricate source URLs, checksums, PGP fingerprints, dependency names, or release versions.
- Do not disable checksum or signature verification to make a build pass.
- Do not use `pacman -Sy` as a standalone update pattern on a rolling-release system.
- Do not push to the AUR, adopt/disown a package, or submit deletion/merge requests without clear user authorization.
- Show destructive commands and explain their impact before asking the user to run them.

## Compatibility

The skills use the open Agent Skills format and are intended for compatible coding agents. Agent discovery and installation paths vary by client; use the client's documented skill installation mechanism when available.

## Development and validation

Run the repository checks before submitting changes:

```sh
python3 scripts/validate-skills.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
bash -n install.sh
bash -n tests/test-installer.sh
bash tests/test-installer.sh
```

The GitHub Actions workflow runs these checks on pushes and pull requests.

See [CONTRIBUTING.md](CONTRIBUTING.md) for authoring conventions and review expectations.

## Sources

Packaging guidance should be checked against primary documentation, especially:

- [ArchWiki: AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [ArchWiki: PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [ArchWiki: Creating packages](https://wiki.archlinux.org/title/Creating_packages)
- [ArchWiki: makepkg](https://wiki.archlinux.org/title/Makepkg)
- [ArchWiki: .SRCINFO](https://wiki.archlinux.org/title/.SRCINFO)
- [ArchWiki: namcap](https://wiki.archlinux.org/title/Namcap)
- [ArchWiki: AUR helpers](https://wiki.archlinux.org/title/AUR_helpers)
- [ArchWiki: Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [ArchWiki: Building in a clean chroot](https://wiki.archlinux.org/title/Building_in_a_clean_chroot)
- [Agent Skills specification](https://agentskills.io/specification)

ArchWiki is community-maintained documentation. When behavior is version-sensitive, confirm it against the installed man page and current Arch project documentation. The coverage map is a curated map of AUR and package-building knowledge, not a claim to cover unrelated ArchWiki topics.

## License

This repository's skill instructions, scripts, and documentation are distributed under the MIT License. See [LICENSE](LICENSE). This license does not change the license of software packaged by an individual PKGBUILD.
