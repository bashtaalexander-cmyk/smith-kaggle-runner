from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class GateInput:
    quota_total: timedelta
    quota_used: timedelta
    observed_at: datetime
    now: datetime
    active_events: int
    queued_workflows: int
    running_workflows: int
    requested_session_timeout: timedelta | None
    requested_timeout_server_enforced: bool
    provider_global_cap: timedelta | None
    safety_margin: timedelta
    protected_reserve: timedelta
    max_observation_age: timedelta = timedelta(minutes=15)


@dataclass(frozen=True)
class GateResult:
    allowed: bool
    reason: str
    available: timedelta
    worst_case_charge: timedelta | None
    remaining_after_worst_case: timedelta | None


def evaluate(value: GateInput) -> GateResult:
    """Fail-closed arithmetic gate; it cannot authorize or start a run."""
    available = value.quota_total - value.quota_used
    if value.now.tzinfo is None or value.observed_at.tzinfo is None:
        return GateResult(False, "timestamps_must_be_timezone_aware", available, None, None)
    if value.now - value.observed_at > value.max_observation_age:
        return GateResult(False, "quota_or_activity_observation_stale", available, None, None)
    if value.observed_at > value.now + timedelta(seconds=5):
        return GateResult(False, "observation_from_future", available, None, None)
    if min(value.active_events, value.queued_workflows, value.running_workflows) < 0:
        return GateResult(False, "negative_activity_count", available, None, None)
    if value.active_events or value.queued_workflows or value.running_workflows:
        return GateResult(False, "existing_activity_present", available, None, None)
    if value.requested_timeout_server_enforced and value.requested_session_timeout is not None:
        session_cap = value.requested_session_timeout
        if value.provider_global_cap is not None:
            session_cap = min(session_cap, value.provider_global_cap)
    elif value.provider_global_cap is not None:
        session_cap = value.provider_global_cap
    else:
        return GateResult(False, "no_authoritative_server_cap", available, None, None)
    worst_case = session_cap + value.safety_margin
    remaining = available - worst_case
    if remaining < value.protected_reserve:
        return GateResult(False, "protected_reserve_would_be_breached", available, worst_case, remaining)
    return GateResult(True, "arithmetic_gate_satisfied", available, worst_case, remaining)
