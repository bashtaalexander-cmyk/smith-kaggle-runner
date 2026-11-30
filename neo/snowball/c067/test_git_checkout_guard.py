from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from git_checkout_guard import verify_clean_checkout


def git(root: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True)
    return result.stdout.strip()


class GitCheckoutGuardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        git(self.root, "init", "-q")
        git(self.root, "config", "user.email", "cpu@example.invalid")
        git(self.root, "config", "user.name", "CPU Test")
        (self.root / "module.py").write_text("VALUE = 1\n")
        git(self.root, "add", "module.py")
        git(self.root, "commit", "-qm", "base")
        self.base = git(self.root, "rev-parse", "HEAD")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_clean_exact_head_is_accepted(self) -> None:
        verdict = verify_clean_checkout(self.root, expected_revision=self.base)
        self.assertTrue(verdict.accepted)
        self.assertEqual(verdict.head, self.base)

    def test_tracked_modification_is_rejected(self) -> None:
        (self.root / "module.py").write_text("VALUE = 2\n")
        self.assertEqual(verify_clean_checkout(self.root, expected_revision=self.base).reason, "checkout_dirty")

    def test_untracked_file_is_rejected(self) -> None:
        (self.root / "scratch.py").write_text("debug = True\n")
        self.assertEqual(verify_clean_checkout(self.root, expected_revision=self.base).reason, "checkout_dirty")

    def test_wrong_head_is_rejected(self) -> None:
        (self.root / "module.py").write_text("VALUE = 2\n")
        git(self.root, "add", "module.py")
        git(self.root, "commit", "-qm", "next")
        self.assertEqual(verify_clean_checkout(self.root, expected_revision=self.base).reason, "head_revision_mismatch")

    def test_unresolvable_expected_revision_is_rejected(self) -> None:
        verdict = verify_clean_checkout(self.root, expected_revision="0" * 40)
        self.assertEqual(verdict.reason, "expected_revision_unresolvable")

    def test_nested_directory_is_not_accepted_as_checkout_root(self) -> None:
        nested = self.root / "pkg"
        nested.mkdir()
        self.assertEqual(verify_clean_checkout(nested, expected_revision=self.base).reason, "checkout_root_mismatch")

    def test_non_repository_is_rejected(self) -> None:
        outside = Path(self.temp.name) / "plain"
        outside.mkdir()
        self.assertEqual(verify_clean_checkout(outside, expected_revision=self.base).reason, "not_a_git_checkout")


if __name__ == "__main__":
    unittest.main(verbosity=2)
