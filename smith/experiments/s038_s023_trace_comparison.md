# S038 — S023 versus best 2/6 baseline trace metrics

UTC: 2026-11-29

Official arms: baseline run 45332756251 and S023 run 46201097887.

Official score: baseline 2/6, S023 1/6.

Transition: rich_3063 PASS→FAIL. No FAIL→PASS transition. rich_3454 remained PASS.

The two artifacts were downloaded by exact run and artifact name. Metrics use the already reviewed s026_trace_metrics.py parser.

## Target comparison

### rich_3063

- baseline: 29 calls, 12 edit attempts, 4 rejected edits, 3 missing-argument rejects, first confirmed edit 397.0181210041046 s, 2 tests (2 successful), submit 588.1337561607361 s.
- s023: 28 calls, 9 edit attempts, 0 rejected edits, 0 missing-argument rejects, first confirmed edit 35.843016147613525 s, 0 tests (0 successful), submit 431.4449465274811 s.

### fastapi_15763

- baseline: 36 calls, 13 edit attempts, 11 rejected edits, 10 missing-argument rejects, first confirmed edit none s, 0 tests (0 successful), submit 303.24390149116516 s.
- s023: 31 calls, 6 edit attempts, 4 rejected edits, 4 missing-argument rejects, first confirmed edit 65.8585205078125 s, 0 tests (0 successful), submit 173.22396516799927 s.

## Mechanism gate

S023 fastapi_15763 missing-argument events: 4.

S023 fastapi_15763 possible mutating run_command fallback events: 0.

These counts establish whether the intended mechanism appeared in the trace. They do not establish semantic correctness.

Full task text, command bodies, observations and generated patches were excluded from committed summaries.

## Decision

S023 is rejected because paired official score decreased and rich_3063 regressed. Select the next ablation only after reading the relevant full traces from artifact 15286967917.
