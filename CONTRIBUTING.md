# Contributing

Thanks for improving aur-skills. Contributions should make the guidance more accurate, safer, easier to discover, and easier to maintain.

## Skill structure

- One top-level directory per independently discoverable skill.
- Every skill directory contains a `SKILL.md` with valid Agent Skills frontmatter.
- The frontmatter `name` must exactly match the directory name.
- Descriptions should state what the skill does and when an agent should activate it.
- Keep each SKILL.md focused and preferably below 500 lines.
- Put detailed references in that skill's `references/` directory and scripts in `scripts/`.
- Use relative links from the skill root and keep reference chains shallow.

## Content standards

- Prefer official Arch documentation, installed man pages, upstream project documentation, and primary source repositories.
- State version-sensitive behavior with a source link and a reminder to verify the installed version.
- Never invent commands, CLI flags, config keys, package names, checksums, fingerprints, or policy requirements.
- Distinguish required policy from recommendations and common practice.
- Explain dangerous commands and provide a safe inspection command first.
- Never recommend disabling package integrity checks as a routine workaround.
- Keep package licensing separate from the license applied to the PKGBUILD and other packaging-source files.
- Avoid repeating long explanations across skills; link to the focused specialist skill instead.
- Mark examples and placeholders clearly; never leave a plausible-looking fake checksum, fingerprint, package name, or source URL that an agent could mistake for verified data.
- State what an action proves and what it does not prove. A successful build is not a security or functional guarantee.

## Required checks

Run locally:

```sh
python3 scripts/validate-skills.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
bash -n install.sh
bash -n tests/test-installer.sh
bash tests/test-installer.sh
```

GitHub Actions runs the same checks on pull requests and pushes.

## Pull request expectations

A useful pull request explains:

- Which workflow or skill is affected.
- Why the change is needed.
- Which official/upstream sources support factual changes.
- What validation was run.
- Any known limitation or behavior that still needs manual verification.

Do not claim a build was validated unless it was actually built in an Arch environment.

## ArchWiki-backed content

For factual Arch packaging changes, cite the current primary ArchWiki article and, where behavior is command-specific, the installed man page or upstream tool documentation. Check the specialist package guideline linked from the Arch package-guidelines index when changing language/framework-specific recipes. Distinguish current AUR submission rules from guidance aimed at official repository maintainers. Do not claim a topic was reviewed if only its index entry was inspected.
