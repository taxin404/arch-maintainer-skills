"""Safety and behavior checks for the optional remote Arch build template."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "aur-build" / "templates" / "github-actions-arch-build.yml"
GUIDE = ROOT / "aur-build" / "references" / "low-resource-remote-builds.md"


class RemoteBuildTemplateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.workflow = TEMPLATE.read_text(encoding="utf-8")
        cls.guide = GUIDE.read_text(encoding="utf-8")

    def test_template_is_documented(self) -> None:
        self.assertIn("github-actions-arch-build.yml", self.guide)
        self.assertIn("still build it locally", self.guide)

    def test_template_uses_read_only_github_permissions(self) -> None:
        self.assertIn("permissions:\n  contents: read", self.workflow)
        self.assertIn("persist-credentials: false", self.workflow)

    def test_template_uses_hosted_runner_and_arch_container(self) -> None:
        self.assertIn("runs-on: ubuntu-24.04", self.workflow)
        self.assertIn("archlinux:base-devel", self.workflow)
        self.assertNotIn("self-hosted", self.workflow)

    def test_template_does_not_use_privileged_pull_request_trigger(self) -> None:
        self.assertIn("  pull_request:", self.workflow)
        self.assertNotIn("pull_request_target", self.workflow)

    def test_template_does_not_reference_secrets_or_publish(self) -> None:
        self.assertNotIn("secrets.", self.workflow)
        self.assertNotIn("git push", self.workflow)
        self.assertNotIn("pkgctl release", self.workflow)

    def test_template_forwards_script_input_and_installs_git(self) -> None:
        self.assertIn("docker run --rm -i", self.workflow)
        self.assertIn("pacman -Syu --noconfirm --needed sudo namcap git", self.workflow)
        self.assertIn("pacman -Q pacman sudo namcap git", self.workflow)

    def test_template_runs_expected_package_checks(self) -> None:
        for command in (
            "bash -n PKGBUILD",
            "namcap PKGBUILD",
            "makepkg --printsrcinfo",
            "makepkg --verifysource",
            "makepkg --cleanbuild --syncdeps --noconfirm",
            'namcap "$package"',
            "bsdtar -tf",
        ):
            with self.subTest(command=command):
                self.assertIn(command, self.workflow)
        self.assertNotIn("namcap -e depends", self.workflow)

    def test_template_uses_valid_github_expression_syntax(self) -> None:
        self.assertNotIn("${${", self.workflow)
        for expression in (
            "arch-package-build-${{ github.workflow }}-${{ github.ref }}",
            "arch-package-${{ github.run_id }}-${{ github.run_attempt }}",
            "arch-build-log-${{ github.run_id }}-${{ github.run_attempt }}",
        ):
            with self.subTest(expression=expression):
                self.assertIn(expression, self.workflow)

    def test_template_triggers_for_all_package_repository_changes(self) -> None:
        self.assertIn("  pull_request:\n  workflow_dispatch:", self.workflow)
        self.assertNotIn("    paths:", self.workflow)

    def test_template_fails_on_namcap_pkgbuild_error_findings(self) -> None:
        self.assertIn('pkgbuild_audit="$(namcap PKGBUILD 2>&1)"', self.workflow)
        self.assertIn("grep -Eq '(^|[[:space:]])E:' <<< \"$pkgbuild_audit\"", self.workflow)
        self.assertIn("Namcap reported errors in PKGBUILD.", self.workflow)
        error_pattern = r"(^|\\s)E:"
        self.assertRegex("PKGBUILD E: missing license", error_pattern)
        self.assertNotRegex("PKGBUILD W: optional cleanup", error_pattern)

    def test_template_fails_on_namcap_error_findings(self) -> None:
        self.assertIn('namcap_output="$(namcap "$package" 2>&1)"', self.workflow)
        self.assertIn("grep -Eq '(^|[[:space:]])E:' <<< \"$namcap_output\"", self.workflow)
        self.assertIn("namcap_errors=1", self.workflow)
        self.assertIn('if [[ "$namcap_errors" -ne 0 ]]', self.workflow)
        self.assertIn("Namcap reported one or more errors", self.workflow)
        error_pattern = r"(^|\s)E:"
        self.assertRegex("package E: missing license", error_pattern)
        self.assertNotRegex("package W: optional cleanup", error_pattern)

    def test_template_preserves_logs_and_limits_artifact_retention(self) -> None:
        self.assertIn("build.log", self.workflow)
        self.assertIn("remote-build-environment.txt", self.workflow)
        self.assertIn("actions/upload-artifact@v4", self.workflow)
        self.assertIn("retention-days: 7", self.workflow)
        self.assertIn("if: always()", self.workflow)

    def test_guide_explains_remote_build_boundaries(self) -> None:
        self.assertIn("not a devtools clean-chroot build", self.guide)
        self.assertIn("never pushes to the AUR", self.guide)
        self.assertIn("not a general remote-build service", self.guide)


if __name__ == "__main__":
    unittest.main()
