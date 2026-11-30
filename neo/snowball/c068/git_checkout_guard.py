from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import subprocess


@dataclass(frozen=True)
class CheckoutVerdict:
    accepted: bool
    reason: str
    head: str | None = None


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        check=False,
        capture_output=True,
        text=True,
    )


def verify_clean_checkout(root: Path, *, expected_revision: str) -> CheckoutVerdict:
    """Derive HEAD from git and reject non-root, dirty, or wrong-base trees."""
    resolved = root.resolve(strict=False)
    top = _git(resolved, "rev-parse", "--show-toplevel")
    if top.returncode != 0:
        return CheckoutVerdict(False, "not_a_git_checkout")
    actual_root = Path(top.stdout.strip()).resolve()
    if actual_root != resolved:
        return CheckoutVerdict(False, "checkout_root_mismatch")
    head_result = _git(resolved, "rev-parse", "HEAD")
    if head_result.returncode != 0:
        return CheckoutVerdict(False, "head_unavailable")
    head = head_result.stdout.strip()
    expected = _git(resolved, "rev-parse", "--verify", f"{expected_revision}^{{commit}}")
    if expected.returncode != 0:
        return CheckoutVerdict(False, "expected_revision_unresolvable", head)
    if head != expected.stdout.strip():
        return CheckoutVerdict(False, "head_revision_mismatch", head)
    status = _git(resolved, "status", "--porcelain=v1", "--untracked-files=all")
    if status.returncode != 0:
        return CheckoutVerdict(False, "status_unavailable", head)
    if status.stdout:
        return CheckoutVerdict(False, "checkout_dirty", head)
    return CheckoutVerdict(True, "accepted", head)
