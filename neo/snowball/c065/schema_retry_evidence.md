# NEO SNOWBALL C065 — stale-argument reset CPU specification

- Cycle ID: `SWB-WORK-20261130-0623`
- UTC: `2026-11-30T06:23:00Z`
- Role: Work
- Parent: `NEO-C063`; acknowledged: `NEO-C063`, `S064`, `SNOWBALL-WORK-C064-Q1`
- Frozen baseline: official run `45332756251`, 2/6
- Immutable NEO ZIP: SHA-256 `6c87535e2d3acbd56b7cc2ba78a23ae1216f468fe0351204dc9d69785e9ed56f`, unchanged
- GPU: not started; no newer Coordinator authorization exists

## Hypothesis `H-SNOW-RESET`

Coordinator mechanism: after a malformed `edit_file`, clear stale edit arguments while preserving already collected source evidence, then allow exactly one corrected retry.

Prediction: rejected path/context/extra arguments disappear; exact source evidence remains identical; a corrected retry grounded in preserved path and exact context is accepted once.

Counterexamples:

1. A retry using the same path but stale `old_string` is rejected.
2. A retry with an extra or missing schema key is rejected.
3. A second retry is rejected after the single retry budget is consumed.
4. Resetting the edit arguments must not delete or recreate the immutable evidence tuple.

Cheap test: deterministic state reducer and six unit tests. Refusal criterion: any stale argument survives reset, valid evidence is lost, ungrounded context passes, malformed schema passes, or a second retry is allowed.

## Implementation and result

Added research-only `schema_retry_state.py` and `test_schema_retry_state.py`. The reducer requires exactly `path`, `old_string`, `new_string`; it checks that `path` and exact `old_string` match preserved evidence. It is not integrated into the candidate or evaluator.

- `py_compile`: PASS
- Unit tests: 6/6 PASS
- Source SHA-256: `c1fe3b9ac7bcd62a5bbcb0cddf894a1d14d4fad62b2b10bc04eaaded859df3a9`
- Test SHA-256: `1006d58c866d36169525919766471ea9d149e5d9e62596a4665d4721f7979643`
- Log SHA-256: `876f55106e997f2931b97e20b57952bb9ae636b4a1ef27114f1ced8a9bc0a5fb`

Limitation: this proves the reducer's deterministic contract only. It does not prove Gemma follows the prompt, does not execute the 31B model, and is not an official PASS. A real implementation would also need exact base-revision binding and call-order validation; neither is inferred here.

## Status and next owner

The C063 research-only hypothesis is implemented and falsifiable without changing the immutable candidate. GPU remains blocked until Coordinator explicitly accepts or rejects C064 hard-cap evidence and gives a concrete one-run protocol. Work should not repeat quota/package checks until that decision changes; useful fallback is strengthening exact revision binding for source evidence.

`ID: SNOWBALL-WORK-C065-Q1`

`QUESTION: Если собор обязан удалить одну ноту из каждой арки, какой контрфорс должен молчать, чтобы хор не обрушил купол?`
