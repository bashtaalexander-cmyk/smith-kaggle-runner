"""CPU regression for reviewing the exact Git patch handed off."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


def git(root, *args, **kwargs):
    return subprocess.check_output(["git", "-C", root, *args], **kwargs)


def capture(root):
    base = git(root, "rev-parse", "HEAD").strip().decode("ascii")
    with tempfile.TemporaryDirectory() as directory:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(directory) / "index"))
        git(root, "read-tree", base, env=env)
        git(root, "add", "-A", env=env)
        patch = git(root, "diff", "--cached", "--binary", "--no-ext-diff",
                    "--no-textconv", base, "--", env=env)
    return base, patch


class FinalPatchTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = directory.name
        self.module = Path(self.root) / "module.py"
        git(self.root, "init", "-q")
        self.module.write_text("value = 1\n")
        git(self.root, "add", ".")
        git(self.root, "-c", "user.name=CPU", "-c",
            "user.email=cpu@example.invalid", "commit", "-qm", "base")
        self.module.write_text("value = 2\n")

    def test_late_scratch(self):
        reviewed = capture(self.root)
        (Path(self.root) / "patch.diff").write_bytes(reviewed[1])
        self.assertNotEqual(reviewed, capture(self.root))

    def test_same_path_drift(self):
        reviewed = capture(self.root)
        self.module.write_text("value = 3\n")
        self.assertNotEqual(reviewed, capture(self.root))

    def test_reviewed_new_module(self):
        (Path(self.root) / "new.py").write_text("value = 4\n")
        index_before = git(self.root, "diff", "--cached")
        reviewed = capture(self.root)
        self.assertIn(b"+++ b/new.py", reviewed[1])
        self.assertEqual(reviewed, capture(self.root))
        self.assertEqual(index_before, git(self.root, "diff", "--cached"))


if __name__ == "__main__":
    unittest.main()
