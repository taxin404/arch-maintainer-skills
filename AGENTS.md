# Instructions for AI agents

This repository is an agent-independent Arch Linux package-maintenance toolkit. It must remain usable by different AI products, models, local agents, and API-based agents. Do not assume that conversation history, model memory, tools, or vendor-specific configuration will be available.

## Read this before doing work

At the beginning of a task in this repository:

1. Read README.md and this file.
2. Read MAINTENANCE/NEW-AGENT-PROMPT.md when entering from another provider/session; then read MAINTENANCE/STATUS.md, MAINTENANCE/DECISIONS.md, and MAINTENANCE/BACKLOG.md.
3. Read the newest entries in MAINTENANCE/WORKLOG.md and the current MAINTENANCE/HANDOFF.md.
4. Read the relevant skill(s), beginning with arch-maintainer/SKILL.md for broad package-maintenance work.
5. Inspect the current Git branch, remote, working-tree status, recent commits, and the exact files involved.
6. Treat repository files and Git history as the source of truth. Conversation summaries are helpful context, not authoritative project state.

If a continuity file conflicts with the actual repository, verify the repository and update the continuity file. Never silently follow stale instructions.

## Provider-neutral behavior

- Use the open Agent Skills format and ordinary Markdown, shell, Python, and Git wherever possible.
- Do not add instructions that require a particular model, vendor, API, proprietary memory feature, or orchestration framework.
- Tool access differs between agents. Check which capabilities are actually available; do not claim to have browsed, built, tested, installed, pushed, scheduled, or monitored anything without evidence.
- If an operation needs a capability the current agent lacks, leave a precise handoff: what is blocked, the exact command or information needed, and what must be verified afterward.
- Prefer portable commands and primary documentation. Where a command is version-sensitive, tell the agent to inspect the installed tool's help/man page.
- Never place API keys, access tokens, passwords, private SSH keys, signing keys, or other secrets in repository files, prompts, logs, or handoffs.

## Work discipline

- Inspect before editing. Preserve uncommitted user work and unrelated files.
- Make the smallest coherent change that satisfies the task.
- Separate facts, assumptions, recommendations, and unknowns.
- Validate changes with the relevant checks. Record exact commands, environment, and results.
- Do not mark a check as passed if it was not run. Do not treat a successful build as proof of runtime correctness, security, or reproducibility.
- Never publish to AUR, official Arch repositories, custom repositories, or public issue trackers without explicit authorization.
- Never perform destructive operations or change system state without the required approval.
- Keep skill instructions focused. Put detailed procedures in references and reusable forms in templates.

## Keep project continuity current

At the end of every substantive repository task:

1. Update MAINTENANCE/STATUS.md with the actual current state.
2. Append a dated entry to MAINTENANCE/WORKLOG.md. Never rewrite old entries to make history look cleaner.
3. Update MAINTENANCE/BACKLOG.md: mark completed items only when their acceptance criteria are met, and add newly discovered work.
4. Add an entry to MAINTENANCE/DECISIONS.md only when a durable design or policy decision is made.
5. Rewrite MAINTENANCE/HANDOFF.md as a concise handoff for the next agent. Include current branch, latest known commit, changed files, validation evidence, blockers, and the next concrete action.
6. Keep the documentation and handoff free of secrets and unnecessary personal information.

A task is not fully documented until another agent can understand what changed, why it changed, what was tested, what remains, and how to continue without asking the previous agent.

## Handoff quality

Do not write vague notes such as "continue improving the project." Name the exact skill/file, problem, relevant source, expected change, validation command, and acceptance condition. Link to repository paths and commits where possible.

This file is a repository convention. Not every AI product automatically reads AGENTS.md; when it is not loaded automatically, the user should invoke the arch-maintainer skill or ask the agent to read this file.
