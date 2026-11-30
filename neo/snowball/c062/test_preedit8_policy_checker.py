from __future__ import annotations

import unittest

from preedit8_policy_checker import Event, check


class PreEditPolicyTests(unittest.TestCase):
    def test_counterexample_premature_edit_before_localization(self) -> None:
        verdict = check(
            [
                Event(1, "edit", tracked_production=True),
                Event(2, "read", grounded=True),
            ]
        )
        self.assertFalse(verdict.accepted)
        self.assertEqual(verdict.reason, "premature_ungrounded_production_edit")

    def test_valid_edit_at_cap_after_grounding(self) -> None:
        verdict = check(
            [
                Event(1, "search", grounded=True),
                Event(2, "read", grounded=True),
                Event(8, "edit", tracked_production=True),
            ]
        )
        self.assertTrue(verdict.accepted)
        self.assertEqual(verdict.first_production_edit, 8)

    def test_schema_error_requires_immediate_corrected_retry(self) -> None:
        accepted = check(
            [
                Event(1, "search", grounded=True),
                Event(7, "read", grounded=True),
                Event(8, "edit", result="schema_error"),
                Event(9, "edit", tracked_production=True),
            ]
        )
        self.assertTrue(accepted.accepted)

        rejected = check(
            [
                Event(1, "search", grounded=True),
                Event(8, "edit", result="schema_error"),
                Event(9, "search", grounded=True),
                Event(10, "edit", tracked_production=True),
            ]
        )
        self.assertFalse(rejected.accepted)
        self.assertEqual(rejected.reason, "schema_retry_not_immediate_or_still_invalid")

    def test_ambiguous_match_requires_unique_context_read(self) -> None:
        accepted = check(
            [
                Event(1, "search", grounded=True),
                Event(7, "read", grounded=True),
                Event(8, "edit", result="ambiguous_match"),
                Event(9, "read", grounded=True),
                Event(10, "edit", tracked_production=True),
            ],
            cap=10,
        )
        self.assertTrue(accepted.accepted)

        rejected = check(
            [
                Event(1, "search", grounded=True),
                Event(8, "edit", result="ambiguous_match"),
                Event(9, "edit", tracked_production=True),
            ],
            cap=10,
        )
        self.assertFalse(rejected.accepted)
        self.assertEqual(rejected.reason, "ambiguous_match_requires_grounding_read")

    def test_scratch_only_diff_is_not_production_edit(self) -> None:
        verdict = check(
            [
                Event(1, "search", grounded=True),
                Event(6, "edit", tracked_production=False),
                Event(9, "reproducer"),
            ]
        )
        self.assertFalse(verdict.accepted)
        self.assertEqual(verdict.reason, "search_after_cap_without_production_edit")


if __name__ == "__main__":
    unittest.main(verbosity=2)
