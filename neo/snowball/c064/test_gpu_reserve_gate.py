from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone

from gpu_reserve_gate import GateInput, evaluate


NOW = datetime(2026, 11, 30, 2, 20, tzinfo=timezone.utc)


def base(**overrides: object) -> GateInput:
    values: dict[str, object] = {
        "quota_total": timedelta(hours=30), "quota_used": timedelta(hours=3, minutes=56),
        "observed_at": NOW - timedelta(minutes=2), "now": NOW, "active_events": 0,
        "queued_workflows": 0, "running_workflows": 0,
        "requested_session_timeout": timedelta(seconds=3000),
        "requested_timeout_server_enforced": True,
        "provider_global_cap": timedelta(hours=12), "safety_margin": timedelta(hours=2),
        "protected_reserve": timedelta(hours=10),
    }
    values.update(overrides)
    return GateInput(**values)  # type: ignore[arg-type]


class ReserveGateTests(unittest.TestCase):
    def test_fresh_zero_activity_requested_timeout_preserves_reserve(self) -> None:
        result = evaluate(base())
        self.assertTrue(result.allowed)
        self.assertEqual(result.available, timedelta(hours=26, minutes=4))
        self.assertEqual(result.worst_case_charge, timedelta(hours=2, minutes=50))
        self.assertEqual(result.remaining_after_worst_case, timedelta(hours=23, minutes=14))

    def test_global_cap_fallback_preserves_reserve(self) -> None:
        result = evaluate(base(requested_session_timeout=None, requested_timeout_server_enforced=False))
        self.assertTrue(result.allowed)
        self.assertEqual(result.worst_case_charge, timedelta(hours=14))
        self.assertEqual(result.remaining_after_worst_case, timedelta(hours=12, minutes=4))

    def test_active_kaggle_event_fails_closed(self) -> None:
        self.assertEqual(evaluate(base(active_events=1)).reason, "existing_activity_present")

    def test_queued_workflow_fails_closed(self) -> None:
        self.assertEqual(evaluate(base(queued_workflows=1)).reason, "existing_activity_present")

    def test_stale_observation_fails_closed(self) -> None:
        self.assertEqual(evaluate(base(observed_at=NOW - timedelta(minutes=16))).reason,
                         "quota_or_activity_observation_stale")

    def test_server_timeout_works_without_shape_specific_global_cap(self) -> None:
        result = evaluate(base(provider_global_cap=None))
        self.assertTrue(result.allowed)
        self.assertEqual(result.worst_case_charge, timedelta(hours=2, minutes=50))

    def test_no_authoritative_server_cap_fails_closed(self) -> None:
        result = evaluate(base(provider_global_cap=None, requested_timeout_server_enforced=False))
        self.assertEqual(result.reason, "no_authoritative_server_cap")

    def test_insufficient_quota_fails_closed(self) -> None:
        self.assertEqual(evaluate(base(quota_used=timedelta(hours=18))).reason,
                         "protected_reserve_would_be_breached")


if __name__ == "__main__":
    unittest.main(verbosity=2)
