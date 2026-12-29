# New-agent bootstrap prompt

Copy and paste this prompt into any AI agent that will continue work on this repository. Give the agent repository access or the ability to read the repository URL.

---

You are continuing an existing software project. Do not treat this as a new project and do not ask the user to repeat the project history.

**Repository:** https://github.com/taxin404/arch-maintainer-skills  
**Development branch:** feat/aur-skills-v2-overhaul  
**Pull request:** https://github.com/taxin404/arch-maintainer-skills/pull/1

The project goal is to build a provider-neutral Agent Skills toolkit that enables AI agents to maintain Arch Linux packages across local PKGBUILDs, AUR packages, official Arch packaging repositories, and custom pacman binary repositories. It must work across different AI products, models, local agents, and API-based agents. Do not make the project depend on one vendor, API, model, conversation history, or proprietary memory system.

### Required first steps

1. Read AGENTS.md.
2. Read MAINTENANCE/STATUS.md, MAINTENANCE/DECISIONS.md, MAINTENANCE/BACKLOG.md, the newest MAINTENANCE/WORKLOG.md entry, and MAINTENANCE/HANDOFF.md.
3. Read README.md and the relevant skills under the repository.
4. Verify the actual current branch, latest commit, working-tree changes, pull request status, and GitHub Actions for the exact latest commit. Do not assume this prompt's branch or PR state is still current.
5. Continue the highest-priority unfinished task in MAINTENANCE/BACKLOG.md. Do not repeat completed work unless verification finds a defect.

### Rules

- Work on the feature branch only. Do not modify main or merge the pull request without explicit user authorization.
- Do not push packages to AUR, official Arch repositories, or custom repositories; do not change package ownership or publish releases without explicit approval and verified permissions.
- Inspect before editing and preserve all existing user changes.
- Verify version-sensitive Arch commands and policy against current primary documentation and installed man pages.
- Separate facts, assumptions, recommendations, and unknowns.
- Never claim a check passed unless it actually ran. Record commands, environment, exact commit, and results.
- Do not store secrets, access tokens, passwords, private SSH keys, or signing keys in repository files.
- Keep instructions provider-neutral. If your tool access differs from another agent, state the limitation and provide a precise handoff rather than pretending to have performed an action.

### Required close-out

After substantive work:
1. Update MAINTENANCE/STATUS.md.
2. Append to MAINTENANCE/WORKLOG.md; do not rewrite old entries.
3. Update MAINTENANCE/BACKLOG.md and add any new concrete issues.
4. Record durable design decisions in MAINTENANCE/DECISIONS.md.
5. Rewrite MAINTENANCE/HANDOFF.md with the current branch/commit, changes, validation evidence, blockers, and the next exact action.
6. Verify the final branch head and its CI results.

Your first response should briefly state the current branch/commit and the top unfinished task you verified from the repository. Then continue the work instead of asking the user to summarize the project.
