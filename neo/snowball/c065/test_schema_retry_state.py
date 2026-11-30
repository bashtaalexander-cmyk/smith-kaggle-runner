from __future__ import annotations

import unittest

from schema_retry_state import RetryState, SourceEvidence, corrected_retry, on_schema_error, stage_edit


EVIDENCE = SourceEvidence("pkg/module.py", "base-sha", "return old_value")


class SchemaRetryResetTests(unittest.TestCase):
    def test_schema_error_clears_all_stale_edit_arguments(self) -> None:
        staged = stage_edit(
            RetryState((EVIDENCE,)),
            {"path": "wrong.py", "old_string": "stale offset", "new_string": "bad", "extra": "leak"},
        )
        reset = on_schema_error(staged)
        self.assertEqual(reset.pending_edit_args, ())
        self.assertEqual(reset.schema_retry_remaining, 1)

    def test_reset_preserves_source_evidence_byte_for_byte(self) -> None:
        initial = RetryState((EVIDENCE,))
        self.assertIs(on_schema_error(initial).evidence, initial.evidence)

    def test_one_grounded_corrected_retry_is_accepted(self) -> None:
        reset = on_schema_error(RetryState((EVIDENCE,)))
        retried = corrected_retry(
            reset,
            {"path": "pkg/module.py", "old_string": "return old_value", "new_string": "return new_value"},
        )
        self.assertEqual(retried.schema_retry_remaining, 0)
        self.assertIn(("new_string", "return new_value"), retried.pending_edit_args)

    def test_retry_with_stale_context_is_rejected(self) -> None:
        reset = on_schema_error(RetryState((EVIDENCE,)))
        with self.assertRaisesRegex(ValueError, "not grounded"):
            corrected_retry(
                reset,
                {"path": "pkg/module.py", "old_string": "stale offset", "new_string": "return new_value"},
            )

    def test_retry_with_extra_or_missing_schema_keys_is_rejected(self) -> None:
        reset = on_schema_error(RetryState((EVIDENCE,)))
        with self.assertRaisesRegex(ValueError, "exactly"):
            corrected_retry(
                reset,
                {"path": "pkg/module.py", "old_string": "return old_value", "new_string": "x", "extra": "y"},
            )

    def test_second_retry_is_rejected(self) -> None:
        reset = on_schema_error(RetryState((EVIDENCE,)))
        first = corrected_retry(
            reset,
            {"path": "pkg/module.py", "old_string": "return old_value", "new_string": "return new_value"},
        )
        with self.assertRaisesRegex(ValueError, "unavailable"):
            corrected_retry(
                first,
                {"path": "pkg/module.py", "old_string": "return old_value", "new_string": "again"},
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
