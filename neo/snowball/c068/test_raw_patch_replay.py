from __future__ import annotations

from hashlib import sha256
import subprocess
import tempfile
import unittest
from pathlib import Path

from raw_patch_replay import fingerprint, replay


def git(root: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True).stdout


class RawPatchReplayTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        git(self.root, "init", "-q")
        git(self.root, "config", "user.email", "cpu@example.invalid")
        git(self.root, "config", "user.name", "CPU Test")
        self.file = self.root / "module.py"
        self.file.write_bytes(b"VALUE = 1\n")
        git(self.root, "add", "module.py")
        git(self.root, "commit", "-qm", "base")
        self.base = git(self.root, "rev-parse", "HEAD").decode().strip()
        self.file.write_bytes(b"VALUE = 2\n")
        self.patch = git(self.root, "diff", "--binary", "--no-ext-diff")
        git(self.root, "checkout", "--", "module.py")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_exact_raw_patch_hash_check_apply_and_diff(self) -> None:
        result = replay(self.root, expected_revision=self.base, raw_patch=self.patch)
        self.assertTrue(result.accepted)
        self.assertEqual(result.raw_patch_sha256, sha256(self.patch).hexdigest())
        self.assertEqual(self.file.read_bytes(), b"VALUE = 2\n")
        self.assertIsNotNone(result.applied_diff_sha256)

    def test_terminal_newline_is_not_normalized_before_hashing(self) -> None:
        self.assertTrue(self.patch.endswith(b"\n"))
        self.assertNotEqual(fingerprint(self.patch), fingerprint(self.patch[:-1]))

    def test_wrong_base_bytes_fail_apply_check_without_mutation(self) -> None:
        self.file.write_bytes(b"OTHER = 9\n")
        git(self.root, "add", "module.py")
        git(self.root, "commit", "-qm", "other")
        result = replay(self.root, expected_revision=git(self.root, "rev-parse", "HEAD").decode().strip(), raw_patch=self.patch)
        self.assertEqual(result.reason, "git_apply_check_failed")
        self.assertEqual(self.file.read_bytes(), b"OTHER = 9\n")

    def test_dirty_tree_is_rejected_before_apply(self) -> None:
        self.file.write_bytes(b"DIRTY = 1\n")
        result = replay(self.root, expected_revision=self.base, raw_patch=self.patch)
        self.assertEqual(result.reason, "checkout:checkout_dirty")
        self.assertEqual(self.file.read_bytes(), b"DIRTY = 1\n")

    def test_untracked_scratch_is_rejected_before_apply(self) -> None:
        (self.root / "reproduce_issue.py").write_text("print('scratch')\n")
        self.assertEqual(replay(self.root, expected_revision=self.base, raw_patch=self.patch).reason,
                         "checkout:checkout_dirty")

    def test_empty_patch_is_rejected(self) -> None:
        result = replay(self.root, expected_revision=self.base, raw_patch=b"")
        self.assertEqual(result.reason, "empty_raw_patch")


if __name__ == "__main__":
    unittest.main(verbosity=2)
