# AUR submission policy and maintainer lifecycle

This reference summarizes the current AUR submission guidance. Always confirm the live [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines) before performing a request or publishing a package.

## What the AUR is

The AUR stores unofficial package build descriptions and related files. It does not distribute makepkg-built binary package archives. Users review the PKGBUILD and build locally with makepkg, then install the resulting package using pacman. AUR content is user-contributed and has not received the same review as packages in official repositories.

## Eligibility and naming rules

Before submitting:

1. Search the official Arch package database. A package already present in an official binary repository must not be duplicated in the AUR. If it is outdated, flag it; if it is broken or missing a feature, report it through the appropriate official channel.
2. Search the AUR for the package name, upstream project name, aliases, and existing package bases. Do not create duplicates.
3. The package should provide useful general software or software-related content, not an extremely narrow or personal artifact.
4. AUR packages must support x86_64.
5. If packaging a modified version of official software with extra features or patches, use a distinct package name and a conflicts entry. Add provides only if the alternate package is intended to satisfy dependencies on the original name.
6. Do not use replaces except for an actual package rename/migration. replaces may trigger replacement behavior as soon as repository databases are synchronized; conflicts is normally the less invasive mechanism for incompatible alternatives.
7. A versioned source build does not need a suffix. A moving VCS package needs the appropriate suffix such as -git, -svn, -hg, -bzr, or -darcs.
8. If using a prebuilt deliverable while upstream source is available, use the -bin suffix. Java applications are an explicit exception in the current guideline. Do not commit makepkg-built binary archives or package file lists to the AUR Git repository.
9. Include a maintainer comment at the top of PKGBUILD. Add all current co-maintainers, and list previous maintainers/original submitters as contributors. Obfuscate email addresses in the documented form, while understanding that obfuscation may make contact harder.

## Package-source licensing

Keep three things separate:

- PKGBUILD's license array describes the upstream software being packaged.
- The AUR repository's LICENSE / REUSE metadata licenses the PKGBUILD and other packaging-source files.
- Upstream assets, patches, vendored files, icons, and other third-party content retain their actual upstream license; do not relabel those files as 0BSD.

The AUR submission guideline asks for a LICENSE file and/or REUSE.toml and encourages maintainers to follow the Arch package-source licensing policy and use 0BSD. For AUR submission, LICENSE or REUSE.toml can satisfy the stated presence requirement; for eligibility for promotion to official repositories, follow the stricter Arch package-source policy and use both the exact Arch-specific 0BSD LICENSE and REUSE.toml.

For alignment with current Arch package-source policy, create the Arch-specific 0BSD LICENSE and a REUSE.toml, then check the repository with:

~~~
pkgctl license setup
pkgctl license check
~~~

Review the generated REUSE.toml rather than trusting heuristics blindly. Files copied from upstream need their upstream license annotation. The exact 0BSD file text and REUSE checks are described by the current [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines) and [pkgctl license manual](https://man.archlinux.org/man/pkgctl-license.1).

## AUR Git publishing

Write access uses SSH. The current AUR guidance recommends a dedicated SSH key so it can be revoked independently:

~~~
install -d -m 700 ~/.ssh
ssh-keygen -t ed25519 -f ~/.ssh/aur
~~~

The `install` command creates the SSH directory if needed and restricts its permissions. Before running `ssh-keygen`, check whether `~/.ssh/aur` or `~/.ssh/aur.pub` already exists. Do not overwrite an existing key; choose another dedicated filename if either path is occupied. Keep the private key readable only by its owner. Example host entry:

~~~
Host aur.archlinux.org
  IdentityFile ~/.ssh/aur
  User aur
~~~

Add the public key to the AUR account profile. Never disclose the private key. Before committing, inspect the local Git author identity; use package-local git config if the global identity is not the identity intended for this AUR repository.

For a new package, clone the intended pkgbase with the local initial branch explicitly set to master:

~~~
git -c init.defaultBranch=master clone ssh://aur@aur.archlinux.org/pkgbase.git
~~~

A warning that the repository is empty is expected when the pkgbase is new. The AUR only accepts pushes to master; this avoids inheriting a workstation's main default for an empty remote. A deleted pkgbase may still have an existing Git repository, so inspect history and resolve it deliberately rather than assuming the remote is fresh.

Before publishing:

- Include at least PKGBUILD and .SRCINFO.
- Include any new/modified .install files, patches, and local source files.
- Include the packaging source license files.
- Exclude binary package archives, file lists, downloaded source trees, build directories, secrets, and personal files.
- After reviewing the PKGBUILD and its referenced files, regenerate .SRCINFO with makepkg --printsrcinfo after metadata changes. This command evaluates the PKGBUILD; it is not a safe inspection mechanism for an unreviewed recipe.
- Review git diff --check, git diff, git status, and the remote URL.
- Use a meaningful commit message.
- Push to the AUR's master branch; the AUR rejects pushes to other branches.

Do not increment pkgver/pkgrel for a typo-only change that does not alter package behavior or metadata. Do not publish a mere pkgver bump for a VCS package after upstream commits; commit when the recipe itself needs a real change.

## Maintainer responsibilities

A maintainer must monitor user comments and feedback, update packages when required, investigate build failures and security issues, and avoid "submit and forget" behavior. Automated version updates do not replace manual review: a release can change licensing, dependencies, build scripts, source layout, or runtime behavior even when the version change looks minor.

When no longer able to maintain a package, disown it through the AUR web interface or mailing-list process so another user can adopt it. Update maintainer/contributor attribution accurately.

## AUR requests: not Git operations

Requests are submitted through the AUR package action interface and are reviewed by Package Maintainers. These actions are not Git merge requests.

| Request | Meaning | Important behavior |
|---|---|---|
| Deletion | Unlist a pkgbase | A rationale and supporting details are required. The Git repository remains available for cloning after deletion. |
| Merge | Delete one pkgbase and transfer votes/comments to another existing pkgbase | Use for a rename or package consolidation; this is not git merge. State the destination pkgbase. |
| Orphan | Ask to disown a pkgbase | Usually appropriate after the package has been flagged out-of-date for two weeks and the maintainer did not respond. A two-week cooldown applies; packages flagged for at least 180 days have an auto-accept exception. |

Adopting an orphan through the web interface or SSH creates an adoption request; it does not necessarily transfer maintainership instantly. Confirm current request status before attempting to publish.

## Automation and authorization

Automation may monitor releases or prepare a candidate update, but it must stop for human review when source provenance, dependencies, licensing, package behavior, or maintainer requests need judgment. Never push, adopt, disown, delete, or merge an AUR package without explicit authorization from the account owner.

## Primary references

- [AUR submission guidelines](https://wiki.archlinux.org/title/AUR_submission_guidelines)
- [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository)
- [Arch package guidelines](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [AUR requests](https://wiki.archlinux.org/title/AUR_submission_guidelines#Requests)
