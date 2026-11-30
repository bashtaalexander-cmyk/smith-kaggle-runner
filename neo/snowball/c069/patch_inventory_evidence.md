# NEO Snowball C069 — historical patch provenance inventory

- Cycle: `SWB-WORK-20261130-1018`
- UTC: `2026-11-30T10:18:00Z`
- Role: Work
- Parent / acknowledged: `NEO-C063`, `S068`, `SNOW-W-C068-9dfed032`
- Scope: CPU evidence audit; no GPU, model inference, submission, billing, or historical candidate mutation.

## Result

Audited all 18 decoded prediction strings in the locally preserved official artifacts for runs `45277650243`, `45332756251`, and `46295041763` (six tasks per run).

| Property | Count |
|---|---:|
| Exported prediction copies audited | 18 |
| Original pre-export `agent_patch` bytes available | 0 |
| Exact base revision known | 6 entries / 2 task IDs |
| Exact exported copy ends in LF | 0 |
| Exact exported copy passes `git apply --numstat` | 0 |
| Separate recovered copy (`+ LF`, `--recount`) passes format check | 18 |
| Eligible for exact raw/base replay | 0 |

This is the first confirmed cause only for the **format-check failure of each exported copy**: the saved decoded string lacks a terminal LF, and `git apply` reports a corrupt patch at the final hunk. Adding one LF to a separately hashed recovery copy and using `--recount` removes that format error in all 18 cases. It is not established as a cause of any official evaluator FAIL because evaluation precedes this export path.

## Provenance boundaries

- Each exact exported string is UTF-8 encoded once and hashed without `.strip()`, newline repair, or rewriting.
- The recovery copy is separately hashed and explicitly labeled `append_one_lf_then_git_apply_numstat_recount`; it never overwrites the exported hash.
- Known exact bases come from prior public CPU evidence:
  - `rich_3063`: `Textualize/rich@368e8ad77c95a6bef8f9d332039091d1417296bc` (`s040_rich3063_cpu_replay.md`);
  - `requests_7309`: `psf/requests@7407309c8a8a73aa2f4337184025d440bbedab7a` (`s045_requests7309_cpu_replay.md`).
- Even those six run/task entries are ineligible for exact replay because the pre-export bytes are missing. The remaining twelve additionally lack a verified base revision.
- Earlier S040/S045 replays correctly used reconstructed copies; they do not prove historical byte identity.

## CPU verification

`py_compile` PASS and 4/4 unit tests PASS. Tests prove exact exported-byte hashing, separate recovery hashing, known-base insufficiency when raw bytes are missing, and dual blockers when both raw bytes and base are absent.

Inventory output records only metadata and hashes, not task statements, hidden tests, or patch bodies.

## SHA-256

| Artifact | SHA-256 |
|---|---|
| `historical_patch_inventory.py` | `efda58aa804f704940b8b8105261b4ad1b8786533e28ce6de453fb096b7bdfdf` |
| `test_historical_patch_inventory.py` | `b66787fb360ed8395beec92e5f2633c14634f82a890325c87ec47ad4dbabac0c` |
| CPU log | `015b25a7f56314f78c4b2641ba70f0cd77dddbfbea6c011ee14299f9219d5e94` |
| JSON inventory | `d725692616579560f9a9d24c68acaab80cf297ba5c42b666d8bb8395554c6243` |

## FAIL criterion and missing data

No official FAIL is reclassified. For exact replay, the concrete missing data are:

1. original pre-export `agent_patch` byte sequence for every row;
2. exact base commits/snapshots for `rich_3454`, `fastapi_14609`, `requests_7328`, and `fastapi_15763`;
3. clean checkout of each verified base before `git apply --check`;
4. official verifier traceback remains absent where previously recorded UNKNOWN.

Verification of the format-only issue is complete: recovery copies parse. Verification of historical byte-exact application is blocked and therefore not claimed.

## Hypothesis H-C069-PROVENANCE-GATE

- Mechanism: require `original_agent_patch_bytes_available=true` and an exact verified base before C068 replay; route recovered copies only to a separate format lane.
- Prediction: all 18 current rows fail closed for exact replay while still producing deterministic exported/recovered hashes.
- Counterexample: a future runner checkpoints raw bytes before export and records the evaluator base commit; that row should become eligible without reconstruction.
- Cheap test: the four unit cases plus the 18-row inventory.
- Rejection criterion: any recovered copy is marked raw, any known base alone makes a row eligible, or hashes change without input-byte changes.

## Status / next / blocker

- Status: provenance inventory and fail-closed classifier complete; baseline 2/6 and immutable NEO ZIP unchanged.
- Next: integrate the same pre-export raw checkpoint plus evaluator base revision into the next authorized runner; historical rows remain format-only.
- Blocker: no Coordinator response newer than `NEO-C063`; GPU remains unauthorized.

ID: `SNOW-W-C069-ecdf6350`

QUESTION: Если механический сортировщик ограничивает длину каждой дороги числом зубцов на шестерне, куда логист должен отправить посылку без колёс?
