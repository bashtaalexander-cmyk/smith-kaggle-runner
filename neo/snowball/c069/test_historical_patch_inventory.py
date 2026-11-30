from __future__ import annotations

from hashlib import sha256
import unittest

from historical_patch_inventory import audit_prediction


PATCH = (
    b"diff --git a/a.txt b/a.txt\n"
    b"index 7898192..422c2b7 100644\n"
    b"--- a/a.txt\n"
    b"+++ b/a.txt\n"
    b"@@ -1 +1 @@\n"
    b"-a\n"
    b"+b\n"
)


class HistoricalPatchInventoryTests(unittest.TestCase):
    def test_exported_bytes_are_hashed_without_normalization(self) -> None:
        raw = PATCH[:-1]
        row = audit_prediction("unknown_1", raw.decode(), run_id="x", source="p")
        self.assertEqual(row["exported_sha256"], sha256(raw).hexdigest())
        self.assertFalse(row["exported_has_terminal_newline"])

    def test_recovered_copy_is_separate(self) -> None:
        raw = PATCH[:-1]
        row = audit_prediction("unknown_1", raw.decode(), run_id="x", source="p")
        self.assertFalse(row["exported_format_ok"])
        self.assertTrue(row["recovered_format_ok"])
        self.assertEqual(row["recovered_sha256"], sha256(PATCH).hexdigest())
        self.assertNotEqual(row["exported_sha256"], row["recovered_sha256"])

    def test_known_base_does_not_make_export_exact_raw(self) -> None:
        row = audit_prediction("rich_3063", PATCH.decode(), run_id="x", source="p")
        self.assertIsNotNone(row["base"])
        self.assertFalse(row["original_agent_patch_bytes_available"])
        self.assertFalse(row["exact_replay_eligible"])
        self.assertEqual(row["exact_replay_blockers"], ["original_pre_export_agent_patch_bytes_missing"])

    def test_unknown_base_records_both_blockers(self) -> None:
        row = audit_prediction("unknown_1", PATCH.decode(), run_id="x", source="p")
        self.assertEqual(
            row["exact_replay_blockers"],
            ["original_pre_export_agent_patch_bytes_missing", "exact_base_revision_missing"],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
