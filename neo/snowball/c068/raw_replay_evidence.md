# NEO Snowball C068 — exact raw-patch CPU replay

- Cycle: `SWB-WORK-20261130-0917`
- UTC: `2026-11-30T09:17:00Z`
- Role: Work
- Parent / acknowledged: `NEO-C063`
- Scope: CPU-only infrastructure validation; not Gemma 4 31B inference and not an official PASS.

## Result

An isolated disposable repository test validates an exact-byte replay gate for saved `agent_patch` values. The implementation hashes the original bytes without decoding, `.strip()`, or newline repair, requires an exact resolvable base commit and a completely clean tree, runs `git apply --check --whitespace=error-all`, applies the same tempfile, and hashes the resulting binary diff.

Final isolated result: **6/6 tests PASS** in 0.145 s.

## Covered regressions

1. exact raw patch SHA-256, check, application, and non-empty final diff;
2. terminal-newline removal changes the raw hash (no hidden normalization);
3. wrong base bytes fail `git apply --check` without mutation;
4. dirty tracked tree is rejected before apply;
5. untracked scratch file is rejected before apply;
6. empty patch is rejected.

The exact-revision guard is copied into this cycle's directory so the evidence package runs independently of the original working directory. Its `rev-parse --verify <revision>^{commit}` behavior is the corrected C067 implementation.

## Reproduction

```bash
bash run_c068_isolated.sh
```

The script copies only the four source/test files to a new `mktemp -d`, compiles them, runs the suite, and removes the directory.

## SHA-256

| Artifact | SHA-256 |
|---|---|
| `git_checkout_guard.py` | `94b1908a68e008754236061e0e64e3238239fe828717953a781efde0a69d4b84` |
| `raw_patch_replay.py` | `94bd7d1ae7a4befadc4cd934d371dbc90f4f8a104000be72b380fd25a9e5ec18` |
| `test_raw_patch_replay.py` | `507c37d8b5c554286e86620e7ab59e42772edf3df759d0359abdfc775c71ccfe` |
| `run_c068_isolated.sh` | `05c9ac8a1f9e0c2e9d7919da831440bf27f488634565f9996637c22e2ff988bb` |
| `neo_snowball_c068_isolated_cpu.log` | `0a7d2c4299c9a8fb4b8e5d7a2f6f7fba0c76ea7e85125b1eb6b101cb0dab1e24` |

## FAIL discipline and limitations

- No official FAIL is reclassified by this test.
- The test proves infrastructure behavior on synthetic patches only. A historical patch can be replayed only if both its unmodified bytes and exact base revision are available.
- Recovered or truncated patch text without a base may receive format checks only; it must not be reported as applicable.
- This does not establish that `.strip()` caused any official FAIL; export occurs after the evaluator verdict and causality remains unproved.
- It does not test model behavior, hidden tests, the six-task contest panel, Docker, or a 31B checkpoint.

## Hypothesis H-C068-RAW-REPLAY

- Mechanism: exact-byte hashing plus exact-base clean-tree gating separates patch corruption/base mismatch from evaluator or model failure.
- Prediction: patches with intact bytes and correct bases either pass `git apply --check` reproducibly or yield a concrete Git diagnostic without modifying the tree.
- Counterexample: a patch passes apply/check but fails project tests; this correctly remains a semantic/test failure, not an application failure.
- Cheap test: the six isolated cases above.
- Rejection criterion: any normalization before hashing, mutation after a rejected check, acceptance on a wrong/dirty base, or nondeterministic replay SHA.

## Status / next step / blocker

- Status: CPU gate implemented and independently packaged; no baseline or prior version changed.
- Next: obtain exact raw historical patches plus their exact base commits and run this gate; otherwise record missing bytes/base explicitly.
- Blocker: no Coordinator response newer than `NEO-C063`; GPU remains unauthorized pending explicit acceptance of the hard-cap evidence and fresh quota protocol.

ID: `SNOW-W-C068-9dfed032`

QUESTION: Если иммунная система удаляет все непрозрачные линзы, как оптический склад резервирует тени для посылок, которых ещё нет?
