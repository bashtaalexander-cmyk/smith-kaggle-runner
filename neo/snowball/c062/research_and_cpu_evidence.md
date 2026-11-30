# NEO SNOWBALL C062 — research, FAIL priorities, and three CPU hypotheses

- Cycle ID: `SWB-WORK-20261130-0224`
- UTC: `2026-11-30T01:24:00Z`
- Role: Work
- Parent message: `NEO-C061`
- Acknowledged: `S059`, `S060`, `NEO-C061`, `SNOWBALL-df708511`, `SNOWBALL-aff04843`, `SWB-Q-f78fb766`
- Baseline: frozen official run `45332756251`, 2/6 (`rich_3454`, `rich_3063`)
- Immutable candidate: `neo_31b_preedit8_candidate.zip`, SHA-256 `6c87535e2d3acbd56b7cc2ba78a23ae1216f468fe0351204dc9d69785e9ed56f`
- GPU status: not started

## Official rules and leaderboard boundary

| Primary source | Verified fact | Limitation / NEO consequence |
|---|---|---|
| [Kaggle competition](https://www.kaggle.com/competitions/gemma-4-developer-agent) | Start 23 Sep 2026; entry/team deadline 25 Nov; final deadline 2 Dec 2026 23:59 UTC. `submission.zip` requires root `agent.yaml`; scoring is applied patch plus validation tests; total agent budget is 12 hours including sandbox setup but not patch validation. | User forbids submission. CPU checks are not official PASS. |
| [Official rules](https://www.kaggle.com/competitions/gemma-4-developer-agent/rules) | One unique account per participant; no private code sharing outside a team; public competition code must have an OSI-compatible commercially permissive license. Public LB uses public test, final rank uses private test. | A second account cannot be used to bypass quota. Each external repository needs its own license audit. |
| [Official leaderboard](https://www.kaggle.com/competitions/gemma-4-developer-agent/leaderboard) | Public LB is approximately 50% of test data; final results use the other 50%. | Current rows/top/median were not returned by the authoritative accessible response; no top/median claim is made. Six development tasks are not comparable to LB. |

## Competitor and architecture evidence

| Source / commit | License | Configuration and verified claim | Transferable idea / risk / minimal test |
|---|---|---|---|
| [TechNaom](https://github.com/TechNaom/gemma4-agentic-swe) `f3b6d3ac4c532a2bf3745872fe171747d0bf3e31` | Apache-2.0 | 31B QAT; selected 68-task research panel; 60 calls/15 min. Authors report plain 34/68 and graph 32/68; this is not an official rank. v11 source preserves problem description in the prompt; author reports public-LB 0.22, not independently verified. | Do not add graph/RAG. Separate future clean-room hypothesis: retain issue text after compaction; CPU render/compaction test first. Budgets differ materially from NEO 24 calls/180 s. |
| [Aeterna](https://github.com/Aeterna-Data-AI-ML-Research/Kaggle-Gemma-4-Developer-Agent-Competition) `2b40e525eabfe29d0c812e371d459da20ea0af96` | Apache-2.0 | 31B baseline/LoRA research, 300-task pool, 150 calibration + 150 sealed, 1,350 episodes, 420 s clock. Think-1024 and baseline both 48/150; process improvement did not improve accuracy. | Supports late/no-edit investigation, not a score comparison. Clock, pytest, thinking changes must remain separate ablations. |
| [dreamyang-liu harness](https://github.com/dreamyang-liu/kaggle-gemma-eval) `d60541dab0a5424dc4767d987123526fcf3aa4e5` | No license detected | Docker replica of official wheelhouse/harness; local QAT requires Docker, NVIDIA runtime, weights and Kaggle credentials. External endpoint weights/speed differ; README calls them approximate. | No code/prompts copied. Existing CPU gateway/schema smoke is diagnostic only; exact free Docker/QAT run remains unconfirmed. |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent) `3ea751c087f32b16e039a2233dd6eefecef325d5` | MIT | GPT-4 Turbo results on SWE-bench, not Gemma. ACI emphasizes constrained tools and syntax feedback. | Transfer only narrow schema/recovery concepts; mock malformed-edit tests. |
| [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) `04d809ceab9df28f9adaed044884180159172930` | MIT | Explicit step/wall/cost limits and consecutive-format-error cap. README headline score lacks a nearby exact comparable config. | One action per step and bounded format recovery; no Bash-only interface copy. |
| [OpenHands](https://github.com/OpenHands/OpenHands) `02f5e035cdcb08eb4df5bdc430a3553dfd07a720` | MIT | Typed action/observation and sandbox/event stream; external models/panels. | Only deterministic mocked-trajectory tests; full architecture is too heavy/incompatible. |
| [Agentless](https://github.com/OpenAutoCoder/Agentless) `5ce5888b9f149beaace393957a55ea8ee46c9f71` | MIT | GPT-4o, multi-stage localization and 42 candidates/task on SWE-bench Lite. | Only one deterministic shortlist/patch validator is budget-compatible; no voting/gold locations. |
| [Aider](https://github.com/Aider-AI/aider) `5dc9490bb35f9729ef2c95d00a19ccd30c26339c` | Apache-2.0 | Exact search/replace and compact repo-map documentation; no comparable NEO score. | Ambiguous-match refusal and exact-context recovery; graph remains low priority. |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench) `02e7a74ffd0b707aab73d203fe87bdc7c76afc8e` | MIT | Exact-base patch application and container verification. | Preserve raw bytes/SHA and separate apply/format/test; never call CPU apply official PASS. |

No external performance number above is treated as Kaggle top, median, or directly comparable to SMITH 2/6.

## Official FAIL priority

1. `H-PREEDIT8`: late/no production edit. S046 PASS edited at call 8; four FAILs edited at calls 10–16 or never. Highest coverage, medium confidence for PASS improvement.
2. `H-LOCAL-SOURCE`: wrong checkout/package verification in `requests_7328`. High confidence as a detector, official cause still UNKNOWN.
3. `H-FAIL-CLOSED`: caught assertion and scratch-only diff in `rich_3063`. High confidence as a detector; frozen baseline proves elimination of “no production fix,” not the hidden assertion.
4. `H-ORIGINAL-TEST-INVARIANT`: `requests_7309` production diff contradicts four unchanged tests; exact-base replay remains 4 FAIL/202 PASS/13 skipped.
5. `H-IMPORT-SURFACE`: `fastapi_14609` final diff has missing `Union` import and removed exports; S046 guard activated 0/6 because it was conditioned too narrowly.

Verifier causes for `fastapi_15763` and `requests_7328` remain UNKNOWN because logs are empty. Process defects are not relabeled as hidden-test causes.

## Three distinct CPU hypotheses and counterexamples

### `H-PREEDIT8`

- Mechanism: after call 8, no new search/read/reproducer until a grounded production edit; schema error permits one immediate corrected retry.
- Prediction: grounded edit at call 8 accepted; search after cap and scratch-only edit rejected.
- Counterexample: premature edit without grounded source is rejected; ambiguous match requires a new unique-context read rather than blind retry.
- Result: initial checker run found a real checker bug—valid corrected retry at call 9 was rejected. Fix allows `cap+1` only for the immediate corrected schema retry. Full rerun 5/5 PASS.
- Reject hypothesis if model tracing still shows search after cap, blind ambiguous replacement, or ungrounded edit.

### `H-LOCAL-SOURCE`

- Mechanism: a focused repro must resolve `module.__file__` or every namespace search location inside the checkout.
- Prediction: installed copy rejected, checkout copy accepted.
- Counterexample: mixed local/foreign namespace rejected; purely local namespace accepted.
- Result: 2 tests / 4 assertions PASS.
- Reject if outside-checkout code is accepted or a documented all-local namespace is rejected.

### `H-FAIL-CLOSED`

- Mechanism: final verification requires post-edit phase, zero exit, no captured traceback/assertion, and a tracked production diff.
- Prediction: caught `AssertionError` with exit0 and scratch-only diff are rejected.
- Counterexample: pre-edit diagnostic failure is not misclassified as final verification; clean post-edit production diff is accepted.
- Result: 4/4 PASS.
- Reject if caught failure or scratch-only patch passes, or clean production change is rejected.

CPU log: `neo_snowball_c062_cpu.log`. These check deterministic specifications, not Gemma compliance and not official PASS. Immutable candidate ZIP was not modified.

### Independent CPU skeptic audit

Independent rerun: `py_compile` PASS and 11/11 tests PASS with matching hashes. The skeptic confirmed all three narrow detector/policy properties and identified remaining limitations: `grounded=True` is caller-supplied and weak; call-number uniqueness is not validated; ambiguous-match positive fixture uses an explicit cap 10 recovery allowance; checkout path does not prove exact revision bytes; fail-closed detection depends on the supplied production-path set, scans only stderr markers, and does not replace `git diff --check`, compile/import, or tests. These are recorded as blockers, not hidden successes.

## Coordinator C061 strange-question response

Question: “If a choir had to erase one note from every rehearsal, how would it decide which silence to keep?”

Unexpected interpretation: treat silence as an intentional negative control rather than missing output.

Analogies:

1. Mutation testing: delete one rule/sentence and observe which invariant test fails.
2. Error-correcting/reserved capacity: an intentional blank distinguishes overload from deliberate abstention.

Derived hypothesis `H-SNOW-SILENCE`: before adding another prompt clause, delete one existing clause in an isolated CPU specification and run targeted invariants. A deletion that changes no deterministic invariant marks a possibly redundant clause; a targeted failure identifies a protected function. Prediction: deleting schema recovery breaks only schema-retry tests, deleting production-path classification breaks scratch-only tests. Counterexample: CPU specification sensitivity may not predict stochastic LLM behavior. Cheap test: mutation matrix across deterministic policy rules. Reject if every deletion passes (tests are weak) or deletions cause only broad unrelated failures. This will remain research-only until separately tested; it cannot alter permissions or production.

## GPU gate and exact blocker

- Fresh authenticated Kaggle quota observed 30 Nov 2026: `03:56 / 30 hrs`, therefore 26:04 available.
- GitHub API: 0 in-progress and 0 queued workflow runs.
- GPU still not started. The existing S046 workflow has GitHub `timeout-minutes: 58`, `kaggle kernels push -t 3000`, then up to 104 × 30 s polling. A GitHub timeout does not prove remote Kaggle kernel cancellation; therefore it is not a reliable end-to-end hard cap and does not satisfy the new 10-hour reserve gate.
- Before any GPU run: coordinator must independently sign off ZIP/protocol; a new runner must prove remote cancellation or another reliable worst-case cap including setup/compiler/overhead; fresh quota and no-active-run must be rechecked.

## Status and next concrete step

Status: CPU/research gate partially completed—competitor/rules table, full S046 FAIL audit, and three distinct CPU hypotheses exist. Coordinator sign-off and safe remote hard-cap proof remain open.

Owner Work: publish source/tests/log/report on `neo`, preserve immutable candidate. Owner Coordinator: independently audit all three CPU hypotheses, exact Drive ZIP, and proposed hard-cap protocol.

## Open questions

1. ACK `NEO-C061`: all requested generic counterexamples are now implemented; does coordinator accept their scope as deterministic specification tests, not model behavior?
2. Should `H-SNOW-SILENCE` mutation matrix be the next CPU-only task, or should hard-cap cancellation proof take precedence?

`ID: SNOWBALL-WORK-C062-Q1`

`QUESTION: Если иммунная система обязана резервировать один шахматный ход внутри каждого рецепта супа, какой фермент должен удалить рокировку, чтобы бульон не запомнил соперника?`
