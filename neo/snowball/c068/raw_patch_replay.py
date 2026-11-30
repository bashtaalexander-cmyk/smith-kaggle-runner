from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile

from git_checkout_guard import verify_clean_checkout


@dataclass(frozen=True)
class ReplayResult:
    accepted: bool
    reason: str
    raw_patch_sha256: str
    applied_diff_sha256: str | None = None
    stderr: str = ""


def fingerprint(raw_patch: bytes) -> str:
    """Hash exact bytes; deliberately performs no decoding, stripping, or newline repair."""
    return sha256(raw_patch).hexdigest()


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(["git", "-C", str(root), *args], check=False, capture_output=True)


def replay(root: Path, *, expected_revision: str, raw_patch: bytes) -> ReplayResult:
    raw_sha = fingerprint(raw_patch)
    clean = verify_clean_checkout(root, expected_revision=expected_revision)
    if not clean.accepted:
        return ReplayResult(False, f"checkout:{clean.reason}", raw_sha)
    if not raw_patch:
        return ReplayResult(False, "empty_raw_patch", raw_sha)
    with tempfile.NamedTemporaryFile(prefix="raw-agent-patch-", suffix=".diff") as handle:
        handle.write(raw_patch)
        handle.flush()
        checked = _git(root, "apply", "--check", "--whitespace=error-all", handle.name)
        if checked.returncode != 0:
            return ReplayResult(False, "git_apply_check_failed", raw_sha, stderr=checked.stderr.decode(errors="replace"))
        applied = _git(root, "apply", "--whitespace=error-all", handle.name)
        if applied.returncode != 0:
            return ReplayResult(False, "git_apply_failed_after_check", raw_sha, stderr=applied.stderr.decode(errors="replace"))
    diff = _git(root, "diff", "--binary", "--no-ext-diff")
    if diff.returncode != 0:
        return ReplayResult(False, "git_diff_failed", raw_sha, stderr=diff.stderr.decode(errors="replace"))
    if not diff.stdout:
        return ReplayResult(False, "applied_diff_empty", raw_sha)
    return ReplayResult(True, "accepted", raw_sha, sha256(diff.stdout).hexdigest())
