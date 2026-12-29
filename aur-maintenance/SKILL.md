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

Do not create a duplicate. If a package exists, contact the maintainer or use the documented request/adoption process instead.

## Required repository contents

A normal AUR package repository contains:

- `PKGBUILD`
- `.SRCINFO`
- Any required .install files, patches, local source files, and helper files.
- A license for the packaging source materials.

The package's `license=()` field describes upstream software licensing; it is not the same thing as the license for the PKGBUILD and local packaging materials. 0BSD is a common permissive choice for packaging source files, but it must not be used to misrepresent upstream software licensing.

Regenerate .SRCINFO whenever PKGBUILD metadata changes:

```sh
makepkg --printsrcinfo > .SRCINFO
```

Review the generated diff before committing.

## SSH setup

The AUR uses Git over SSH for package pushes. Generate a dedicated key if needed:

```sh
ssh-keygen -t ed25519 -f ~/.ssh/aur -C "your-identity"
```

Configure the key in `~/.ssh/config`:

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
git clone ssh://aur@aur.archlinux.org/pkgname.git
cd pkgname
# Add the reviewed PKGBUILD, .SRCINFO, license, and required local files.
git add PKGBUILD .SRCINFO LICENSE
git commit -m "Initial package release"
git push origin master
```

The remote package repository is expected to use the AUR's supported branch workflow; current AUR guidance specifies pushes to `master`. Confirm this in current AUR documentation if the service changes.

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
- Preserve attribution to previous contributors where appropriate.
- Do not claim a package is orphaned based only on silence in comments.
- Do not impersonate a maintainer or modify another maintainer's package without permission.
- When the maintainer cannot continue, disown the package using the supported workflow so another user can adopt it.

## Package requests

Deletion, merge, and orphan requests should be submitted through the AUR's official request mechanism with concise, evidence-based rationale. Confirm package identity and request target before submission. A merge request should identify the correct destination package. Never submit a destructive request automatically.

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

## Primary references

- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [AUR web interface](https://aur.archlinux.org/)
- [AUR account settings](https://aur.archlinux.org/account/)
