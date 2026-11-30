from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from fail_closed_verification import verify_final
from source_checkout_guard import module_is_from_checkout


class LocalSourceGuardTests(unittest.TestCase):
    def test_rejects_installed_copy_and_accepts_checkout_copy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout = root / "repo"
            installed = root / "site-packages" / "pkg" / "__init__.py"
            local = checkout / "src" / "pkg" / "__init__.py"
            installed.parent.mkdir(parents=True)
            local.parent.mkdir(parents=True)
            installed.touch()
            local.touch()

            self.assertEqual(
                module_is_from_checkout(str(installed), checkout),
                (False, "outside_checkout"),
            )
            self.assertEqual(
                module_is_from_checkout(str(local), checkout),
                (True, "local_file"),
            )

    def test_namespace_counterexample_is_classified_by_all_locations(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checkout = root / "repo"
            local_namespace = checkout / "src" / "pkg"
            foreign_namespace = root / "site-packages" / "pkg"
            local_namespace.mkdir(parents=True)
            foreign_namespace.mkdir(parents=True)

            self.assertEqual(
                module_is_from_checkout(
                    None,
                    checkout,
                    namespace_locations=[str(local_namespace)],
                ),
                (True, "local_namespace"),
            )
            self.assertEqual(
                module_is_from_checkout(
                    None,
                    checkout,
                    namespace_locations=[str(local_namespace), str(foreign_namespace)],
                ),
                (False, "namespace_outside_checkout"),
            )


class FailClosedVerificationTests(unittest.TestCase):
    def test_caught_assertion_exit_zero_is_rejected(self) -> None:
        result = verify_final(
            phase="post_edit",
            exit_code=0,
            stderr="Traceback (most recent call last):\nAssertionError",
            changed_paths=["rich/markup.py"],
            tracked_production_paths=["rich/markup.py"],
        )
        self.assertEqual(result.reason, "captured_failure_output")

    def test_scratch_only_diff_is_rejected(self) -> None:
        result = verify_final(
            phase="post_edit",
            exit_code=0,
            stderr="",
            changed_paths=["reproduce_issue.py"],
            tracked_production_paths=["rich/markup.py"],
        )
        self.assertEqual(result.reason, "no_tracked_production_diff")

    def test_pre_edit_failure_is_diagnostic_not_final(self) -> None:
        result = verify_final(
            phase="pre_edit",
            exit_code=1,
            stderr="AssertionError",
            changed_paths=[],
            tracked_production_paths=["rich/markup.py"],
        )
        self.assertEqual(result.reason, "diagnostic_not_final_verification")

    def test_clean_post_edit_with_production_diff_is_accepted(self) -> None:
        result = verify_final(
            phase="post_edit",
            exit_code=0,
            stderr="",
            changed_paths=["rich/markup.py"],
            tracked_production_paths=["rich/markup.py"],
        )
        self.assertTrue(result.accepted)


if __name__ == "__main__":
    unittest.main(verbosity=2)
