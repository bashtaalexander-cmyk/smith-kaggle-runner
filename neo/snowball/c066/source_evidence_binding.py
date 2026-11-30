from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path


@dataclass(frozen=True)
class BoundEvidence:
    relative_path: str
    base_revision: str
    file_sha256: str
    context: bytes
    context_offset: int


def bind(root: Path, path: Path, *, base_revision: str, context: bytes) -> BoundEvidence:
    resolved_root = root.resolve(strict=True)
    resolved_path = path.resolve(strict=True)
    if not resolved_path.is_relative_to(resolved_root):
        raise ValueError("path escapes checkout")
    data = resolved_path.read_bytes()
    offsets = [index for index in range(len(data)) if data.startswith(context, index)]
    if len(offsets) != 1:
        raise ValueError("context must occur exactly once")
    return BoundEvidence(
        relative_path=resolved_path.relative_to(resolved_root).as_posix(),
        base_revision=base_revision,
        file_sha256=sha256(data).hexdigest(),
        context=context,
        context_offset=offsets[0],
    )


def validate(root: Path, evidence: BoundEvidence, *, current_revision: str) -> tuple[bool, str]:
    if current_revision != evidence.base_revision:
        return False, "base_revision_mismatch"
    resolved_root = root.resolve(strict=True)
    candidate = (resolved_root / evidence.relative_path).resolve(strict=False)
    if not candidate.is_relative_to(resolved_root):
        return False, "path_escapes_checkout"
    if not candidate.is_file():
        return False, "bound_file_missing"
    data = candidate.read_bytes()
    if sha256(data).hexdigest() != evidence.file_sha256:
        return False, "bound_file_bytes_changed"
    start = evidence.context_offset
    if data[start : start + len(evidence.context)] != evidence.context:
        return False, "bound_context_changed"
    if data.count(evidence.context) != 1:
        return False, "bound_context_ambiguous"
    return True, "accepted"
