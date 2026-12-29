# Next-agent handoff

Last updated: 2026-12-29

## Project state

- Repository: https://github.com/taxin404/arch-maintainer-skills
- Default branch: `main`, protected by active ruleset `protect-main` (id `30783876`): PR-only, squash merge, required checks `validate` and `dco`, branches not required up to date, no bypass actors.
- Baseline `main` commit before the launch work: `7816155`.
- Public-launch work for v1.0.0 is on the `promotion/launch-ready` topic branch in PR [#4](https://github.com/taxin404/arch-maintainer-skills/pull/4). Pull-request state is maintained by GitHub, not this file.
- Do not merge, tag, release, upload the social preview, or post the launch copy without owner authorization.

## Objective and architecture

This is a provider-neutral Agent Skills toolkit for end-to-end Arch Linux package maintenance: local PKGBUILDs, AUR, official Arch packaging Git repositories, and custom pacman binary repositories.

- `arch-maintainer/SKILL.md` is the sole full-lifecycle orchestrator.
- `arch-repository-maintenance/SKILL.md` covers official Arch and custom binary repositories.
- `aur-workflow/SKILL.md` is a subordinate AUR/local-PKGBUILD router.
- Specialist skills own focused procedures; longer detail belongs in each skill's `references/` directory.
- `MAINTENANCE/` is the durable project continuity record; public launch copy and post-merge steps live in `MAINTENANCE/LAUNCH.md`.

## Launch-readiness changes on `promotion/launch-ready`

- `README.md`: rewritten as a concise landing page with hero, install CTA, 13-skill catalog, safety model, limits, and docs links.
- `assets/readme/hero.svg`, `assets/readme/social-preview.svg`, `assets/social-preview.png` (1280x640): pure-SVG hero and rendered social preview.
- `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/CODEOWNERS`, `.github/dependabot.yml`, `.github/ISSUE_TEMPLATE/*`, `.github/PULL_REQUEST_TEMPLATE.md`, `.gitignore`.
- `.github/workflows/validate.yml`: Actions pinned to full commit SHAs with `persist-credentials: false`; pull-request-only `dco` job added.
- `CHANGELOG.md`: `v1.0.0 — 2026-12-29` entry replaces the unreleased headings.
- `MAINTENANCE/LAUNCH.md`: X single post, 7-post thread, alt text, and post-merge release steps.
- GitHub settings applied: Discussions, private vulnerability reporting, Dependabot alerts, web-commit sign-off; topics added: `makepkg`, `pacman`, `arch-linux`.
- Social preview upload was NOT performed (no GitHub API support); use **Settings → General → Social preview** with `assets/social-preview.png`.

## Validation evidence

Local validation on 2026-12-29:
- `python3 scripts/validate-skills.py`: 13 skills and local links across 40 Markdown files validated.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 37 tests passed.
- `bash -n install.sh`, `bash -n tests/test-installer.sh`, `bash tests/test-installer.sh`: passed.
- `python3 /home/taxin/.agents/skills/beautify-github-readme/scripts/audit_readme.py README.md`: passed.
- `hero.svg` rendered at 1200/900/360 px and `social-preview.png` at 1280x640; inspected for clipping and legibility.

PR [#4](https://github.com/taxin404/arch-maintainer-skills/pull/4) is open. Head `d127579` passed both CI events: [push 52500433485](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52500433485) and [pull request 52500471827](https://github.com/taxin404/arch-maintainer-skills/actions/runs/52500471827), including `validate` and `dco`. Confirm the exact final PR head is green before merging. No Arch package was built or published by this work.

## Outstanding review and safety

- The independent Arch packager/Package Maintainer review of `pkgctl repo create`, AUR-to-official promotion, and `pkgctl aur drop-from-repo` is still not recorded (unchanged from the merged baseline).
- Do not execute privileged official-repository transitions, publish to AUR/official Arch/custom repositories, alter package ownership, or perform destructive system operations without verified permissions and explicit authorization.

## Next exact actions

1. Review and merge the promotion PR (squash merge) after `validate` and `dco` pass on the exact head.
2. Upload `assets/social-preview.png` via GitHub **Settings → General → Social preview**.
3. Tag `v1.0.0` and publish the GitHub Release using the notes in `MAINTENANCE/LAUNCH.md`.
4. Post the X copy from `MAINTENANCE/LAUNCH.md`, then record the release URL, tag, commit, and post link in `MAINTENANCE/WORKLOG.md` and `MAINTENANCE/STATUS.md`.
5. Continue the remaining backlog items: recipe-level Namcap `E:` gate, independent Arch review, bounded behavior evaluation suite, and more real-client loading tests.
