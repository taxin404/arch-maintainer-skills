# Release and promotion readiness checklist

This checklist is for publishing a new version of the **arch-maintainer-skills** collection. It is not a package-publishing workflow for AUR or official Arch repositories. Do not create a release, tag, or promote the project merely because the checklist exists.

## 1. Scope and repository state

- [ ] Confirm the intended release scope and version.
- [ ] Read \`AGENTS.md\` and all current \`MAINTENANCE/\` files.
- [ ] Confirm the feature branch, latest commit, working tree, default branch, and PR base/head.
- [ ] Confirm the changelog describes user-visible changes and known limitations.
- [ ] Confirm repository description and topics match the project's full Arch scope.
- [ ] Review all changed files and the complete PR diff.

## 2. Content and policy review

- [ ] Every skill has valid Agent Skills frontmatter and a directory-matching \`name\`.
- [ ] Every local Markdown link resolves; no unintended path escapes or stale repository URLs remain.
- [ ] Each example is clearly illustrative or contains values verified for the exact upstream release.
- [ ] Current Arch policy, AUR policy, devtools/pkgctl behavior, pacman behavior, and Skills CLI syntax have been checked against primary sources.
- [ ] Commands with destructive, privileged, public, or system-changing effects have an inspection step and an explicit authorization gate.
- [ ] Official repository creation, promotion, and retirement guidance has received independent review before being presented as execution-ready.
- [ ] Any unverified external-client or environment compatibility is disclosed rather than implied.

## 3. Automated validation

- [ ] Run \`python3 scripts/validate-skills.py\`.
- [ ] Run \`python3 -m unittest discover -s tests -p 'test_*.py' -v\`.
- [ ] Run \`bash -n install.sh\`.
- [ ] Run \`bash -n tests/test-installer.sh\`.
- [ ] Run \`bash tests/test-installer.sh\`.
- [ ] Confirm GitHub Actions completed successfully for the exact release commit on both push and pull-request events.
- [ ] Inspect all workflow logs and resolve failures; do not rely only on a green badge from an older commit.

These checks validate this repository's metadata, local links, Python validator, shell syntax, and installer behavior. They do not build or test Arch packages and do not prove skill loading in every AI client.

## 4. Agent/client compatibility

- [ ] Install all skills in a clean test project with a supported Skills CLI version (Node.js >=22.20).
- [ ] Record the CLI version, exact command, client and version, target scope, and output.
- [ ] Confirm the installed skill files and references are present.
- [ ] Open at least the main \`arch-maintainer\` skill and one relevant specialist skill in the target client; verify that the client actually loads the instructions rather than merely copying files.
- [ ] Repeat for at least one additional supported client/product.
- [ ] Record unsupported clients, limitations, and failures accurately.

Example installer syntax (run only in a disposable test project):
\`\`\`sh
npx skills add taxin404/arch-maintainer-skills --all
npx skills list
\`\`\`

Use the current CLI documentation for agent-specific targeting and exact options. Do not install test copies over a user's active skill directories without inspecting existing paths first.

## 5. PR review and merge gate

- [ ] PR title/body accurately describe scope, tests, limitations, and remaining external review.
- [ ] Request review from an independent Arch packager/Package Maintainer for privileged official-repository workflows.
- [ ] Resolve or explicitly document all review comments.
- [ ] Confirm CI and review status again at the final head commit.
- [ ] Obtain the repository owner's explicit approval before merging PR #1.
- [ ] Confirm the merge target and chosen merge method; do not change the default branch or rewrite history unexpectedly.

Historical note for PR #1: it was merged on 2026-12-29 at the repository owner's explicit request before an independent Arch packager/Package Maintainer review had been obtained. That review remains outstanding; this merge decision does not satisfy the independent-review checklist item or authorize operational use of privileged official-repository procedures.

## 6. Tag and publish after merge approval

- [ ] Confirm the approved changes are on the intended release branch/default branch.
- [ ] Choose a version and update CHANGELOG.md.
- [ ] Verify the exact commit to tag and ensure the working tree is clean.
- [ ] Create an annotated version tag only after approval.
- [ ] Publish a GitHub Release with release notes and the correct tag.
- [ ] Verify the release page, tag, source archive, and installation instructions.
- [ ] Perform a post-release install test from the published tag in a disposable test project.
- [ ] Record the release URL, tag, commit, test result, and any follow-up in MAINTENANCE/WORKLOG.md and STATUS.md.

## 7. Post-release maintenance

- [ ] Confirm README commands work with the published tag/source.
- [ ] Update the next-agent handoff and backlog.
- [ ] Review any user feedback or compatibility issues.
- [ ] Keep a rollback path: document the prior known-good tag and how to reinstall/pin it.
- [ ] Do not claim ongoing monitoring unless a real, verified mechanism exists.
