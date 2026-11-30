from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Mapping


REQUIRED_EDIT_KEYS = frozenset({"path", "old_string", "new_string"})


@dataclass(frozen=True)
class SourceEvidence:
    path: str
    revision: str
    context: str


@dataclass(frozen=True)
class RetryState:
    evidence: tuple[SourceEvidence, ...]
    pending_edit_args: tuple[tuple[str, str], ...] = ()
    schema_retry_remaining: int = 0


def stage_edit(state: RetryState, args: Mapping[str, str]) -> RetryState:
    return replace(state, pending_edit_args=tuple(sorted(args.items())))


def on_schema_error(state: RetryState) -> RetryState:
    """Clear only rejected edit arguments; preserve immutable source evidence."""
    return RetryState(
        evidence=state.evidence,
        pending_edit_args=(),
        schema_retry_remaining=1,
    )


def corrected_retry(state: RetryState, args: Mapping[str, str]) -> RetryState:
    if state.schema_retry_remaining != 1:
        raise ValueError("corrected retry unavailable")
    if frozenset(args) != REQUIRED_EDIT_KEYS:
        raise ValueError("corrected retry must contain exactly path, old_string, new_string")
    path = args["path"]
    if not any(item.path == path and item.context == args["old_string"] for item in state.evidence):
        raise ValueError("retry is not grounded in preserved source evidence")
    return RetryState(
        evidence=state.evidence,
        pending_edit_args=tuple(sorted(args.items())),
        schema_retry_remaining=0,
    )
