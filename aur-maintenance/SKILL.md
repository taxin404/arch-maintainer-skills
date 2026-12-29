---
name: aur-maintenance
description: "Handles AUR package submission and long-term maintenance: duplicate checks, SSH/Git setup, PKGBUILD and .SRCINFO commits, package adoption, disowning, and supported merge/deletion/orphan requests. Use when publishing or maintaining an AUR package."
---

# AUR submission and maintenance

This skill covers the AUR Git workflow and maintainer responsibilities. It does not authorize an agent to publish changes or alter package ownership without the user's explicit approval.

## Before creating a package

1. Check the official Arch package database for the software. AUR packages must not duplicate packages in official binary repositories, subject only to the documented alternate-patched-package exception.
2. Search the AUR for the package name, upstream name, and common aliases.
3. Confirm the package is useful to other Arch users.
4. Review the current AUR submission guidelines.
5. Complete PKGBUILD review, build, and audit before upload.
6. If installing prebuilt deliverables while upstream source is available, the general AUR convention commonly uses the `-bin` suffix (except the Java case noted in the AUR guide). For non-free applications whose source is unavailable, follow the specific Arch nonfree guideline, which says not to use `-bin`. Never commit a makepkg-built binary archive or package file list.

Do not create a duplicate. If a package exists, contact the maintainer or use the documented request/adoption process instead.

## Required repository contents

A normal AUR package repository contains:

- `PKGBUILD`
- `.SRCINFO`
- Any required .install files, patches, local source files, and helper files.
- A license for the packaging source materials.

The package's `license=()` field describes upstream software licensing; it is not the license for the PKGBUILD and local packaging materials. For AUR submission, current guidance asks for a `LICENSE` file and/or `REUSE.toml` and encourages using 0BSD for packaging-source files. If preparing the package for possible promotion to an official Arch repository, follow the stricter Arch package-source policy: include the exact Arch 0BSD `LICENSE`, include `REUSE.toml`, and run `pkgctl license check`. `pkgctl license setup` is a starting point, not a substitute for reviewing generated annotations. Third-party patches, icons, fonts, and assets retain their real upstream licenses. Never change the packaged software's `license=()` field to 0BSD unless the upstream software itself is 0BSD.

After reviewing the PKGBUILD and referenced files, regenerate .SRCINFO whenever PKGBUILD metadata changes:

```sh
makepkg --printsrcinfo > .SRCINFO
```

`makepkg --printsrcinfo` evaluates the PKGBUILD, so do not use it as a safe way to inspect an unreviewed recipe. Review the generated diff before committing.

## SSH setup

The AUR uses Git over SSH for package pushes. Generate a dedicated key if needed:

```sh
install -d -m 700 ~/.ssh
ssh-keygen -t ed25519 -f ~/.ssh/aur
```

The `install` command creates the SSH directory if needed and restricts its permissions. Before running `ssh-keygen`, check whether `~/.ssh/aur` or `~/.ssh/aur.pub` already exists. Do not overwrite an existing key; choose another dedicated filename if either path is occupied. Configure the new key in `~/.ssh/config`:

```sshconfig
Host aur.archlinux.org
  User aur
  IdentityFile ~/.ssh/aur
  IdentitiesOnly yes
```

Add the public key to the AUR account settings and test:

```sh
ssh -T aur@aur.archlinux.org
```

Do not paste or expose the private key. Use a user-identifying key comment, not an invented AUR service email.

## Initial submission

After reviewing the package and receiving explicit authorization to publish:

```sh
git -c init.defaultBranch=master clone ssh://aur@aur.archlinux.org/pkgname.git
cd pkgname
# Add the reviewed PKGBUILD, .SRCINFO, license, and required local files.
git add PKGBUILD .SRCINFO
# Also stage the package-source license file(s) that actually exist:
# git add LICENSE
# or:
# git add REUSE.toml
git commit -m "Initial package release"
git push origin master
```

The AUR only accepts pushes to `master`. Setting `init.defaultBranch=master` for the empty initial clone avoids inheriting a local Git default of `main`, which would otherwise require a branch correction before the first push. Confirm current AUR guidance if the server workflow changes.

## Updating an existing package

```sh
git clone ssh://aur@aur.archlinux.org/pkgname.git
cd pkgname

# Make and review the required edits.
makepkg --printsrcinfo > .SRCINFO
git diff --check
git diff -- PKGBUILD .SRCINFO

# After explicit approval:
git add PKGBUILD .SRCINFO
git commit -m "Update to version 1.2.3"
git push
```

Use meaningful commit messages. Include any changed helper files and patches. Do not update pkgrel for a typo-only or comment-only change that does not change package behavior/metadata. Follow current Arch versioning guidance for packaging changes.

For VCS packages, do not commit a recipe update solely to publish a newer pkgver resulting from upstream commits. Commit when the packaging recipe or metadata needs a real change.

## Maintainer transitions

- Adoption, disowning, and ownership transitions must follow the AUR web interface and current request policy.
- Preserve maintainer and contributor attribution. Add every current maintainer/co-maintainer at the top of PKGBUILD, and list previous maintainers/original submitters as contributors. Use the AUR's recommended email-obfuscation format, while noting that obfuscation can make contact harder.
- Do not claim a package is orphaned based only on silence in comments.
- Do not impersonate a maintainer or modify another maintainer's package without permission.
- When the maintainer cannot continue, disown the package using the supported workflow so another user can adopt it.

## Package requests

Deletion, merge, and orphan requests are AUR web-interface actions, not Git merge operations. Submit concise, evidence-based rationale and confirm package identity and destination. Deletion unlists a pkgbase but its Git repository remains cloneable. Merge deletes one pkgbase and transfers votes/comments to an existing destination; it is useful for renames. Orphan requests normally follow an out-of-date flag left unanswered for two weeks and have a two-week cooldown; packages flagged for at least 180 days have an auto-accept exception. Adopting an orphan creates an adoption request and does not necessarily transfer maintainership immediately. Never submit a destructive or ownership-changing request automatically.

## Maintenance routine

For packages you maintain:

1. Monitor upstream releases and relevant security advisories.
2. Review AUR comments and out-of-date flags.
3. Rebuild against current Arch dependencies.
4. Recheck source URLs, checksums, signatures, and license changes.
5. Re-run namcap and package archive inspection.
6. Regenerate .SRCINFO when metadata changes.
7. Keep changelog/commit messages meaningful.
8. Respond to breakage reports; flag upstream issues appropriately.
9. Disown the package when you cannot maintain it.

## Pre-push checklist

- [ ] Official repository and AUR duplicate checks completed.
- [ ] PKGBUILD and all local files reviewed.
- [ ] Sources and integrity values verified.
- [ ] Build/test/audit results recorded.
- [ ] .SRCINFO regenerated and diff reviewed.
- [ ] License for packaging source files included.
- [ ] Git diff contains only intended files.
- [ ] User explicitly authorized the push or request.

## Detailed reference

See [AUR policy and maintainer lifecycle](references/aur-policy-and-lifecycle.md) for exact submission rules, SSH/Git workflow, package-source licensing, request semantics, and maintenance policy.

## Primary references

- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [AUR web interface](https://aur.archlinux.org/)
- [AUR account settings](https://aur.archlinux.org/account/)
