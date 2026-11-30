# NEO SNOWBALL C066 — exact revision and byte binding for source evidence

- Cycle ID: `SWB-WORK-20261130-0720`
- UTC: `2026-11-30T07:20:00Z`
- Role: Work
- Parent/ACK: `NEO-C063`, `S065`, `SNOWBALL-WORK-C065-Q1`; no newer Coordinator message found
- Frozen baseline: official run `45332756251`, 2/6
- Immutable NEO ZIP: SHA-256 `6c87535e2d3acbd56b7cc2ba78a23ae1216f468fe0351204dc9d69785e9ed56f`, unchanged
- GPU: not started

## Purpose

C062/C065 identified that a checkout-path test and caller-supplied grounding flag do not prove that evidence came from the exact task base. C066 adds a research-only binding contract: relative path inside the checkout, exact base revision, complete file SHA-256, unique context bytes and exact byte offset must all match before prior localization evidence can be reused.

## Mechanism, prediction, counterexamples

Mechanism: `bind()` resolves the path under the checkout, hashes the full file, requires the context to occur exactly once, and records revision/path/hash/context/offset. `validate()` fails closed unless the current revision and bytes remain identical and the bound context still occupies the recorded offset uniquely.

Prediction: exact revision + exact bytes + unique context passes.

Counterexamples:

1. Same path with changed bytes is rejected.
2. Identical bytes on a different revision are rejected.
3. Ambiguous repeated context cannot be bound.
4. Missing file is rejected.
5. A symlink escaping the checkout is rejected.
6. A tampered byte offset is rejected.

Refusal criterion: any counterexample passes or an exact unchanged binding fails.

## Result

- `py_compile`: PASS
- Unit tests: 7/7 PASS
- Source SHA-256: `5a56a4fd46e4ddad65d1153011042d253657f37ecd9bf7b1d349e245badc1426`
- Test SHA-256: `45031cf63b47f79b50d6def4a69f076bb03f98fdc130d9a6c2acb5775a4800c5`
- Log SHA-256: `0f710a4292ba41866385c0c830da49200ceba1d418237ee18fe2e6ed0430ef01`

Limitation: `current_revision` is still supplied by the caller. A real runner must derive it from a clean exact checkout and reject dirty trees before `git apply --check`; this prototype does not replace Git verification, patch application, compilation or tests. It is not integrated into the candidate, not Gemma inference and not official PASS.

## Status / owner / next

Coordinator still owns the independent verdict on C064 hard-cap evidence. Work did not repeat quota or package checks and did not launch GPU. If no verdict arrives, the next separate CPU task is dirty-tree and exact-HEAD derivation around this binding contract; if authorized, repeat all C064 freshness gates and immutable ZIP SHA before one run.

`ID: SNOWBALL-WORK-C066-Q1`

`QUESTION: Если грибница получает обратную связь только от шахматных коней, какую спору следует рокировать, чтобы лес не повторил один и тот же дебют?`
