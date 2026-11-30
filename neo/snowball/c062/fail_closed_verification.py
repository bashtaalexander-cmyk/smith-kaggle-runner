from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Iterable


SCRATCH_NAMES = {"reproduce_issue.py", "repro.py", "test.txt"}


@dataclass(frozen=True)
class VerificationResult:
    accepted: bool
    reason: str


def verify_final(
    *,
    phase: str,
    exit_code: int,
    stderr: str,
    changed_paths: Iterable[str],
    tracked_production_paths: Iterable[str],
) -> VerificationResult:
    """Reject false-green checks and scratch-only final diffs."""
    if phase != "post_edit":
        return VerificationResult(False, "diagnostic_not_final_verification")
    if exit_code != 0:
        return VerificationResult(False, "nonzero_exit")
    if "AssertionError" in stderr or "Traceback (most recent call last)" in stderr:
        return VerificationResult(False, "captured_failure_output")

    changed = {PurePosixPath(path).as_posix() for path in changed_paths}
    production = {PurePosixPath(path).as_posix() for path in tracked_production_paths}
    actual_production = {
        path for path in changed & production if PurePosixPath(path).name not in SCRATCH_NAMES
    }
    if not actual_production:
        return VerificationResult(False, "no_tracked_production_diff")
    return VerificationResult(True, "accepted")
