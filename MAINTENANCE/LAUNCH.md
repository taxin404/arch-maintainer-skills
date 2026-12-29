# Launch kit

Promotion copy and post-merge steps for the v1.0.0 public launch of
`taxin404/arch-maintainer-skills`. Copy is written for X; character counts
treat every URL as 23 characters (X's t.co rule).

## X single post (257 characters)

```text
Your AI agent can write a PKGBUILD. Can it research upstream, build, audit the package, and stop before publishing without your OK?

arch-maintainer-skills: 13 provider-neutral Agent Skills for the full Arch Linux package lifecycle.

https://github.com/taxin404/arch-maintainer-skills
```

## X thread (7 posts, each under 280)

**1/7** (251)

```text
Most AI packaging help stops at a plausible-looking PKGBUILD. Maintaining an Arch package is the whole lifecycle: research → PKGBUILD → build → audit → publish → maintain. I packaged that lifecycle into 13 provider-neutral Agent Skills for Arch Linux.
```

Attach `assets/social-preview.png` to post 1.

**2/7** (273)

```text
arch-maintainer-skills uses the open Agent Skills format. One orchestrator (arch-maintainer) routes to focused specialists: source research, PKGBUILD authoring, package standards, builds, quality/security audit, AUR, VCS, pacman, helpers, troubleshooting, repo maintenance.
```

**3/7** (278)

```text
Built for real packaging work: never runs makepkg as root, never invents checksums or test results, never disables integrity checks to force a build, keeps AUR / official / custom-repo policy separate, and requires explicit authorization before publishing or changing ownership.
```

**4/7** (156)

```text
No vendor lock-in: plain Markdown + Agent Skills format. Install all 13 for every detected agent with:

npx skills add taxin404/arch-maintainer-skills --all
```

**5/7** (228)

```text
Low on resources? Research, edit, checksum, and statically review locally, then build on a trusted Arch host or with the optional GitHub Actions Arch-container template. It uploads logs and artifacts and never pushes to the AUR.
```

**6/7** (272)

```text
Verified in CI: metadata + links, 37 tests, installer checks, and Skills CLI placement (not runtime loading) for Claude Code and OpenCode. Honest limits: CI doesn't build Arch packages, and privileged official-repo workflows still need independent Arch packager review.
```

**7/7** (110)

```text
Repo + install instructions: https://github.com/taxin404/arch-maintainer-skills

v1.0.0, MIT licensed. Feedback, issues, and PRs welcome.
```

## Image alt text

- **Social preview / attached launch image:** "arch-maintainer-skills: 13 portable Agent Skills for the full Arch Linux package lifecycle — research, PKGBUILD, build, audit, publish, and maintain. Install with npx skills add taxin404/arch-maintainer-skills --all. 13 skills, provider-neutral, Agent Skills format, MIT. github.com/taxin404/arch-maintainer-skills"
- **README hero:** "arch-maintainer-skills: 13 provider-neutral Agent Skills for Arch Linux package maintenance. The arch-maintainer skill routes to aur-pkgbuild, aur-build, aur-quality, and aur-maintenance across research, PKGBUILD, build, audit, publish, and maintain. Install with: npx skills add taxin404/arch-maintainer-skills --all"

## Post-merge steps

1. Merge the promotion PR with squash merge (the `protect-main` ruleset requires the PR and the `validate` + `dco` checks).
2. Upload the social preview in GitHub: **Settings → General → Social preview → Edit → Upload an image** and choose `assets/social-preview.png` (1280×640). The GitHub API does not expose this setting.
3. Create the v1.0.0 tag and GitHub Release from the merged commit:

   ```sh
   git checkout main && git pull
   git tag -a v1.0.0 -m "v1.0.0 — Agent Skills for Arch Linux package maintenance"
   git push origin v1.0.0
   gh release create v1.0.0 --title "v1.0.0 — Agent Skills for Arch Linux package maintenance" --notes-file /tmp/v1.0.0-notes.md
   ```

   Suggested release notes:

   ````markdown
   First public release: 13 provider-neutral Agent Skills for Arch Linux package maintenance across local PKGBUILDs, the AUR, official Arch packaging repositories, and custom pacman repositories.

   ## Highlights

   - `arch-maintainer` orchestrates the full lifecycle and routes to focused specialists for source research, PKGBUILD authoring, package standards, builds, quality audit, AUR maintenance, VCS packaging, pacman, AUR helpers, troubleshooting, and repository maintenance.
   - Worked, clearly illustrative package scenarios for stable source, VCS, prebuilt binary, split, and service packages.
   - Low-resource and remote build guidance plus an optional GitHub Actions Arch-container template that uploads logs/artifacts and never pushes to the AUR.
   - Explicit safety gates: non-root builds, no fabricated checksums or test results, no bypassing integrity checks, and explicit authorization before publishing or ownership changes.

   ## Install

   ```sh
   npx skills add taxin404/arch-maintainer-skills --all
   ```

   ## Scope and limits

   - CI validates skill metadata and local links, runs 37 tests and installer checks, and smoke-tests Skills CLI placement for Claude Code and OpenCode. It does not build Arch packages or prove runtime loading in every client.
   - Privileged official-repository publish/promote procedures should receive independent Arch packager review before operational use.

   License: MIT.
   ````

4. Re-run the post-release install test from the published tag in a disposable directory, then post the X copy above.
5. Record the release URL, tag, commit, social-preview upload, and X post link in `MAINTENANCE/WORKLOG.md` and `MAINTENANCE/STATUS.md`.
