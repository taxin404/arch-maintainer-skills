# Specialized Arch package types: maintainer decision guide

This reference is a routing and review checklist, not a universal PKGBUILD template. Specialized package types have additional filesystem, dependency, runtime, architecture, security, and licensing constraints. Read the current linked Arch guideline and inspect the upstream project before authoring a recipe.

Do not copy an example from an old AUR package just because its technology name matches. Prefer current official package examples where appropriate, and verify exact package names and tool options against the current sync database and installed man pages.

## Electron applications

Start with the current [Electron package guidelines](https://wiki.archlinux.org/title/Electron_package_guidelines).

### Prefer the system Electron runtime when compatible

- Arch provides versioned Electron packages and a metapackage for the latest runtime. Query the current repositories and select the version the application actually supports; do not hardcode a version from an old tutorial.
- Package the application payload, usually resources/app/ or resources/app.asar, and launch it with a wrapper that invokes the matching /usr/bin/electronNN executable.
- Do not copy an entire prebuilt Electron distribution into the package when the system runtime can be used.
- Some applications require ELECTRON_RUN_AS_NODE=1 or other runtime-specific behavior and cannot use the normal system Electron launcher. Visual Studio Code is an example covered by the Arch guide; consult its package guidance instead of forcing the generic wrapper.
- Do not change Electron versions in package.json or package-lock.json with blind sed substitutions. Update the dependency graph with the upstream package manager and review the lockfile.

### Architecture and paths

- An app with compiled native Node/Electron extensions is architecture-dependent.
- An app without native extensions may be architecture-independent; verify every shipped file rather than assuming.
- For an architecture-dependent app using the system runtime, the Arch guide places the app payload under /usr/lib/APPNAME.
- For an architecture-independent app, use /usr/share/APPNAME.
- If bundling a prebuilt Electron runtime is genuinely required, the complete bundled distribution belongs under /opt/APPNAME and is always architecture-dependent.

Determine the Electron version using upstream metadata such as npm pkg get devDependencies.electron in the project directory. Do not run a packaged binary during PKGBUILD authoring just to discover its version.

## Modern .NET and Mono/CLR

Treat modern .NET and Mono as separate packaging targets. The Arch CLR package guidelines are Mono-focused; their mono, arch any, and !strip recommendations are not a generic template for modern .NET applications.

### Modern .NET

Inspect the project file and deployment metadata before choosing a packaging model:

- Read TargetFramework / TargetFrameworks, RuntimeIdentifier / RuntimeIdentifiers, global.json, runtime configuration, and any NuGet lockfiles.
- Decide whether the application is framework-dependent or self-contained. Framework-dependent deployments require the matching system runtime; self-contained deployments bundle a runtime and are platform/architecture-specific.
- Check current official Arch packages for the required runtime/SDK. Names and available versions can change; query the current repository rather than inventing a dependency name. Arch currently packages components such as dotnet-runtime, aspnet-runtime, and dotnet-sdk, including versioned variants.
- Keep NuGet package caches in $srcdir, not a developer's ~/.nuget directory. Prefer committed lockfiles and locked restore where the project supports them; stage all dependencies before an offline build.
- Use the actual target RID for cross-publishing. A linux-x64 output is not architecture-independent; it contains platform-specific artifacts and may include native libraries.
- For a framework-dependent application, declare the correct runtime dependency and verify the application works with the installed Arch runtime version.
- For a self-contained application, inspect bundled runtime libraries, security update responsibility, license notices, and architecture support. Do not bundle a runtime merely because the build output happens to include one.
- Avoid running dotnet publish against a moving dependency graph or restoring packages from the network during package().

Microsoft distinguishes framework-dependent and self-contained publishing. See the [.NET deployment overview](https://learn.microsoft.com/en-us/dotnet/core/deploying/).

### Mono

Only use the Mono-specific Arch guide when the project actually targets Mono-compatible assemblies. Verify that the software runs with the current Mono runtime; .NET-specific P/Invoke, Windows APIs, or DRM may prevent compatibility. Follow the guide's Mono-specific dependency, assembly, launcher, and stripping instructions only for that case.

Do not set arch=('any') or options=('!strip') for every C#/.NET package. Determine architecture and stripping requirements from the actual output and runtime.

## DKMS packages

Start with [DKMS package guidelines](https://wiki.archlinux.org/title/DKMS_package_guidelines) and [Dynamic Kernel Module Support](https://wiki.archlinux.org/title/Dynamic_Kernel_Module_Support).

- Name a DKMS variant with the -dkms suffix.
- Add dkms to depends.
- Do not add linux-headers or another specific kernel-header package to depends. DKMS declares kernel headers as optional dependencies, because users may install different kernels and their corresponding headers.
- Install module source and dkms.conf under /usr/src/PACKAGE_NAME-PACKAGE_VERSION.
- Set PACKAGE_NAME and PACKAGE_VERSION in dkms.conf to the intended module identity and packaged version.
- The package normally ships source for DKMS to compile when a kernel is installed or upgraded. Do not compile/install the .ko module in package(); do not manually call dkms add, dkms build, dkms install, or dkms remove from package hooks when the DKMS pacman hooks already perform this work.
- Do not load or unload modules from a .install script. Loading is a user/system operation; a module can fail or destabilize the running kernel.
- Do not assume DKMS can build for every kernel. Test against supported kernels and document missing headers, API breakage, Secure Boot/signature requirements, and custom-kernel limitations.
- A DKMS package that ships only source files is normally architecture-independent and should use arch=('any'). If it includes architecture-specific helper binaries or other prebuilt payloads, determine the correct architecture from those actual files and follow the current Arch guideline.

Kernel headers are installed by users for the kernel variants they actually run. A DKMS package should not force the default linux-headers package onto users of another kernel.

## Precompiled kernel modules

Start with [kernel module package guidelines](https://wiki.archlinux.org/title/Kernel_module_package_guidelines).

- A precompiled kernel module is tied to a specific kernel build/release and cannot be treated as a general architecture-independent package.
- When software includes a kernel module plus utilities, libraries, firmware, or other shared support files, split the module package(s) from the shared support package.
- Use a package for each supported kernel variant where required. The per-kernel module package should depend on the matching kernel package and on the shared utilities package where appropriate.
- This separation lets users install multiple kernels and their corresponding module packages without file conflicts over shared support files.
- Follow current kernel module destination and packaging conventions; do not hardcode the maintainer's currently running kernel release as a universal target.
- Inspect module dependency metadata, depmod behavior, firmware files, modprobe configuration, signing requirements, and supported kernel versions.
- Never automatically load/unload modules or change boot/security settings as a package installation side effect.

If the software can be packaged as DKMS source instead, compare that model explicitly with per-kernel precompiled modules; do not mix both designs without a clear reason.

## Fonts

Start with [font packaging guidelines](https://wiki.archlinux.org/title/Font_packaging_guidelines).

- Naming conventions are typically ttf-FONTNAME for TrueType and otf-FONTNAME for OpenType; variable families commonly add -variable. These are conventions, not a reason to ignore upstream naming.
- A package description should say that it is a font and identify the type (for example, sans-serif, serif, or monospace).
- Font files are architecture-independent, so arch=('any') is normally appropriate.
- Install fonts under /usr/share/fonts/ in a package-specific directory.
- Do not add fontconfig or xorg-mkfontscale dependencies merely to refresh caches; current pacman hooks handle cache generation. Add a dependency only when the packaged software genuinely requires it.
- Add provides=('ttf-font') only when the family meets the virtual package's criteria.
- Identify family/style metadata with tools such as fc-query; do not trust filenames alone.
- Install the actual upstream license text under /usr/share/licenses/PKGNAME. Check whether the font uses OFL Reserved Font Name clauses and other restrictions on modification/renaming.
- Package only the required font files and supporting license/documentation. Do not mirror a whole fonts repository when a small set of upstream files is sufficient.

## Web applications and services

Start with [web application package guidelines](https://wiki.archlinux.org/title/Web_application_package_guidelines).

- Run each web application as its own unprivileged system user, rather than sharing the generic http account with unrelated applications.
- Use systemd-sysusers configuration to declare the service user/group and systemd-tmpfiles configuration for writable runtime/data directories. Do not create users with arbitrary shell commands in PKGBUILD functions.
- Keep application code and static assets root-owned and read-only under /usr/share/APPNAME where appropriate.
- Keep persistent application state in /var/lib/APPNAME, configuration in /etc/APPNAME, cache in /var/cache/APPNAME, and volatile runtime files in /run/APPNAME, according to the app's real requirements.
- Make only the required directories writable by the service user. Do not recursively chown application code or broad system paths.
- Provide a systemd unit with an explicit User=/Group= and sensible filesystem/process sandboxing where compatible. Do not enable or start the service automatically during package installation.
- Do not install dependencies by running an upstream web installer at package time. Package the required runtime libraries or depend on their Arch packages.
- Review secrets, credentials, initial admin accounts, database setup, migrations, network binding, reverse-proxy assumptions, and backup/upgrade behavior. Never put user-generated data or secrets into the package archive.
- Use a tmpfiles/sysusers/service lifecycle designed to preserve user data during upgrades and removal.

Do not assume every web app uses systemd, a database, or /var/lib; inspect upstream runtime behavior and state clearly when a web app expects external services.

## Proprietary and non-free applications

Start with [non-free applications package guidelines](https://wiki.archlinux.org/title/Nonfree_applications_package_guidelines).

- Read the EULA and license terms before packaging. Determine whether the license permits redistribution of the installer, archive, extracted binaries, bundled libraries, fonts, and update metadata.
- Do not upload or mirror vendor files that may not legally be redistributed. If redistribution is prohibited but the AUR/package workflow permits user-supplied files, reference the exact expected filename and instruct the user to obtain it from the vendor and place it in the build source directory.
- Never bypass authentication, DRM, license checks, regional restrictions, or vendor access controls to obtain a source.
- Apply the current nonfree naming rule rather than blindly adding -bin: when distributing prebuilt deliverables while upstream source is available, the general AUR guidance commonly uses -bin; for non-free software whose source is unavailable, the Arch nonfree guideline specifically says not to use -bin. Check existing package names and the live guideline.
- Inspect vendor installers without executing them where possible. If execution is necessary for extraction, use a disposable unprivileged environment and understand the script before running it.
- Do not assume a proprietary installer can be safely run in prepare() or package(). Prefer extracting files in a controlled build step and staging only the intended paths.
- Include required license notices and attribution in the package. Do not include secrets, user-specific activation data, or embedded credentials.
- Document automatic update mechanisms and disable them when necessary so pacman remains the owner of installed files, if license and application behavior permit.

If the redistribution terms are ambiguous or access-restricted, stop and request a legal/source clarification rather than guessing.

## Security-sensitive packages

For security tooling, VPNs, authentication modules, cryptographic software, endpoint agents, or packages that install privileged helpers:

- Review capabilities, SUID/SGID bits, Linux capabilities, polkit rules, systemd privileges, kernel hooks, firewall changes, and credential storage explicitly.
- Keep privileges narrow and avoid broad CAP_SYS_ADMIN or root execution without a demonstrated requirement.
- Check compiled ELF hardening after building with a suitable inspection tool when relevant; do not weaken Arch compiler/linker hardening flags to silence build issues.
- Review upstream supply-chain and update mechanisms. Do not let a privileged service download and execute mutable code without a deliberate trust model.
- Test in a disposable VM; never experiment with authentication, networking, firewall, or kernel-level changes on the user's primary system.

## References

- [Arch package guidelines index](https://wiki.archlinux.org/title/Arch_package_guidelines)
- [Electron package guidelines](https://wiki.archlinux.org/title/Electron_package_guidelines)
- [CLR package guidelines](https://wiki.archlinux.org/title/CLR_package_guidelines)
- [DKMS package guidelines](https://wiki.archlinux.org/title/DKMS_package_guidelines)
- [Kernel module package guidelines](https://wiki.archlinux.org/title/Kernel_module_package_guidelines)
- [Font packaging guidelines](https://wiki.archlinux.org/title/Font_packaging_guidelines)
- [Web application package guidelines](https://wiki.archlinux.org/title/Web_application_package_guidelines)
- [Nonfree application package guidelines](https://wiki.archlinux.org/title/Nonfree_applications_package_guidelines)
- [Security package guidelines](https://wiki.archlinux.org/title/Security_package_guidelines)
- [.NET deployment overview](https://learn.microsoft.com/en-us/dotnet/core/deploying/)
