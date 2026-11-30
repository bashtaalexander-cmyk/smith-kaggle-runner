from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


SEARCH_ACTIONS = {"search", "read", "reproducer"}


@dataclass(frozen=True)
class Event:
    call: int
    action: str
    result: str = "ok"
    tracked_production: bool = False
    grounded: bool = False


@dataclass(frozen=True)
class Verdict:
    accepted: bool
    reason: str
    first_production_edit: int | None


def check(events: Iterable[Event], *, cap: int = 8) -> Verdict:
    """Validate a generic trace against the proposed pre-edit policy.

    This deterministic checker is only a CPU falsification aid. It is not part
    of the agent ZIP and does not enforce model behavior.
    """
    ordered = sorted(events, key=lambda event: event.call)
    first_production_edit: int | None = None
    evidence_seen = False
    must_retry_schema = False
    ambiguous_context_needed = False

    for event in ordered:
        schema_retry_this_event = False
        if must_retry_schema:
            if event.action != "edit" or event.result == "schema_error":
                return Verdict(False, "schema_retry_not_immediate_or_still_invalid", first_production_edit)
            must_retry_schema = False
            schema_retry_this_event = True

        if ambiguous_context_needed:
            if event.action != "read" or not event.grounded:
                return Verdict(False, "ambiguous_match_requires_grounding_read", first_production_edit)
            ambiguous_context_needed = False
            evidence_seen = True
            continue

        if event.action in {"search", "read"} and event.grounded:
            evidence_seen = True

        if event.action == "edit":
            if event.result == "schema_error":
                must_retry_schema = True
                continue
            if event.result == "ambiguous_match":
                ambiguous_context_needed = True
                continue
            if event.tracked_production:
                if not evidence_seen:
                    return Verdict(False, "premature_ungrounded_production_edit", None)
                first_production_edit = event.call
                allowed_call = cap + 1 if schema_retry_this_event else cap
                if event.call > allowed_call:
                    return Verdict(False, "production_edit_after_cap", first_production_edit)

        if event.call > cap and first_production_edit is None and event.action in SEARCH_ACTIONS:
            return Verdict(False, "search_after_cap_without_production_edit", None)

    if must_retry_schema:
        return Verdict(False, "missing_schema_retry", first_production_edit)
    if ambiguous_context_needed:
        return Verdict(False, "missing_ambiguous_grounding_read", first_production_edit)
    if first_production_edit is None:
        return Verdict(False, "no_tracked_production_edit", None)
    return Verdict(True, "accepted", first_production_edit)
