from __future__ import annotations

import os
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from source_evidence_binding import bind, validate


class SourceEvidenceBindingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "checkout"
        self.root.mkdir()
        self.path = self.root / "pkg" / "module.py"
        self.path.parent.mkdir()
        self.path.write_bytes(b"def f():\n    return old_value\n")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def evidence(self):
        return bind(self.root, self.path, base_revision="base-abc123", context=b"return old_value")

    def test_exact_revision_bytes_and_unique_context_are_accepted(self) -> None:
        self.assertEqual(validate(self.root, self.evidence(), current_revision="base-abc123"), (True, "accepted"))

    def test_same_path_modified_bytes_are_rejected(self) -> None:
        evidence = self.evidence()
        self.path.write_bytes(b"def f():\n    return changed\n")
        self.assertEqual(validate(self.root, evidence, current_revision="base-abc123")[1], "bound_file_bytes_changed")

    def test_identical_bytes_on_wrong_revision_are_rejected(self) -> None:
        self.assertEqual(validate(self.root, self.evidence(), current_revision="other-revision")[1],
                         "base_revision_mismatch")

    def test_ambiguous_context_cannot_be_bound(self) -> None:
        self.path.write_bytes(b"return old_value\nreturn old_value\n")
        with self.assertRaisesRegex(ValueError, "exactly once"):
            self.evidence()

    def test_missing_file_is_rejected(self) -> None:
        evidence = self.evidence()
        self.path.unlink()
        self.assertEqual(validate(self.root, evidence, current_revision="base-abc123")[1], "bound_file_missing")

    @unittest.skipUnless(hasattr(os, "symlink"), "symlink unavailable")
    def test_symlink_escape_is_rejected(self) -> None:
        evidence = self.evidence()
        outside = Path(self.temp.name) / "outside.py"
        outside.write_bytes(self.path.read_bytes())
        self.path.unlink()
        self.path.symlink_to(outside)
        self.assertEqual(validate(self.root, evidence, current_revision="base-abc123")[1], "path_escapes_checkout")

    def test_tampered_offset_is_rejected(self) -> None:
        evidence = replace(self.evidence(), context_offset=0)
        self.assertEqual(validate(self.root, evidence, current_revision="base-abc123")[1], "bound_context_changed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
