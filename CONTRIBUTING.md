# Contributing

Thanks for improving arch-maintainer-skills. Contributions should make the guidance more accurate, safer, more portable across AI agents, easier to discover, and easier to maintain.

Before contributing, read [AGENTS.md](AGENTS.md) and the current project state in MAINTENANCE/. Do not rely on a previous chat or model's memory as the source of truth.

## Skill structure

- One top-level directory per independently discoverable skill.
- Every skill directory contains a SKILL.md with valid Agent Skills frontmatter.
- The frontmatter name must exactly match the directory name.
- Descriptions must state what the skill does and when an agent should activate it.
- Keep each SKILL.md focused; move detailed procedures to that skill's references/ directory.
- Use relative links from the skill root and keep reference chains shallow.
- Use ordinary Markdown and portable scripts where practical.
- Do not require a specific model, provider API, proprietary memory system, or orchestration framework in core skill instructions.

## Content standards

- Prefer official Arch documentation, installed man pages, upstream project documentation, and primary source repositories.
- State version-sensitive behavior with a source link and a reminder to verify the installed version.
- Never invent commands, CLI flags, config keys, package names, checksums, fingerprints, policy requirements, or test results.
- Distinguish required policy from recommendations and common practice.
- Distinguish AUR policy from official repository policy and custom repository owner policy.
- Explain dangerous commands and provide a safe inspection command first.
- Never recommend disabling package integrity checks as a routine workaround.
- Keep the upstream software license separate from the license applied to PKGBUILD and other packaging-source files.
- Avoid repeating long explanations across skills; link to the focused specialist skill instead.
- Mark examples and placeholders clearly; never leave plausible fake checksums, fingerprints, package names, or source URLs that an agent could mistake for verified data.
- State what an action proves and what it does not prove. A successful build is not a security, runtime, or reproducibility guarantee.
- Treat PKGBUILDs, source archives, build scripts, install scripts, patches, and helper output as untrusted input until reviewed.
- Require explicit authorization for remote publication, ownership changes, public issue actions, and destructive operations.

## Cross-agent continuity

The repository must be maintainable by different AI agents and human contributors:

- Treat Git history and MAINTENANCE/ files as the durable record.
- Update MAINTENANCE/STATUS.md, WORKLOG.md, BACKLOG.md, and HANDOFF.md after every substantive task.
- Add durable architectural/policy choices to DECISIONS.md.
- Record exact checks, environment, outcome, and checks not run.
- Never store credentials, tokens, private keys, or secrets in continuity files.
- Handoff notes must name exact files, commits, problems, evidence, and next actions.

When maintaining an individual package, use arch-maintainer/references/PACKAGE-MAINTENANCE-RECORD.md where long-term continuity is useful. Do not force extra state files into simple one-off packaging tasks.

## Required checks

Run locally:

~~~
python3 scripts/validate-skills.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
bash -n install.sh
bash -n tests/test-installer.sh
bash tests/test-installer.sh
~~~

For changes to packaging commands or policy, verify the current Arch documentation/man pages. For shell scripts, review error handling, quoting, path safety, and behavior on failure. Do not claim CI passed until the exact commit's workflow has completed successfully.

## Pull request expectations

A useful pull request explains:

- Which workflow or skill is affected.
- Why the change is needed.
- Which official/upstream sources support factual changes.
- What validation was run and against which commit/environment.
- Any known limitation, uncertainty, or behavior that still needs manual verification.

Do not claim a package was validated unless the relevant checks actually ran in an Arch environment. Do not merge or publish on behalf of a maintainer without explicit authorization.
