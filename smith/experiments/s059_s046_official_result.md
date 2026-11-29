# S059 — S046 official result and FAIL audit

Date: 2026-11-29 (Europe/Paris)

## Verdict

Official workflow: https://github.com/bashtaalexander-cmyk/smith-kaggle-runner/actions/runs/46295041763

S046 scored **1/6**. It produced no FAIL→PASS transition and regressed `rich_3063` from PASS to FAIL. S046 is rejected. The frozen best remains run `45332756251`, **2/6** (`rich_3454`, `rich_3063`).

- Candidate SHA-256: `dfecf3f29bda6d7017890cfd7ebd06e875a7d45d7e7151e9ce83016e03b8c546`
- Evaluator config SHA-256: `ab30ebf95690cc16e69d57407eefb5fc000aba9219741deaebb4b7533313509d`
- Artifact ID: `15324911868`
- Artifact digest: `sha256:5454c316ac0f1dc659748f395cfa11e9c279313cfe4ed593a39321950543183e`
- `official-verdicts.jsonl` SHA-256: `79557d18030bc4d6cd2e8acba88963be9213048752efa15417b9df2266418d6c`
- `predictions.jsonl` SHA-256: `f26e06896069a5d5d3a7c8a7691aff2f97eb27cbbfe832bc658a257c94e0d230`
- Drive evidence: https://drive.google.com/file/d/1vbocQj4xJXwToHz_DwdS89jBRsUl4HvX/view
- Post-run Kaggle quota: `03:56 / 30 hrs` used; **26:04 free GPU time remains**. No billing and no duplicate run.

| task | S046 | exit | seconds | calls | frozen | transition |
|---|---:|---:|---:|---:|---:|---|
| rich_3454 | PASS | 0 | 118.7068 | 14 | PASS | PASS→PASS |
| fastapi_14609 | FAIL | 2 | 362.5212 | 24 | FAIL | FAIL→FAIL |
| requests_7328 | FAIL | 1 | 501.6056 | 24 | FAIL | FAIL→FAIL |
| rich_3063 | FAIL | 1 | 369.6502 | 14 | PASS | PASS→FAIL |
| fastapi_15763 | FAIL | 1 | 218.1599 | 24 | FAIL | FAIL→FAIL |
| requests_7309 | FAIL | 1 | 140.2114 | 21 | FAIL | FAIL→FAIL |

## Required FAIL audit

### fastapi_14609

The final diff is statically broken: `fastapi/_compat/main.py` uses runtime `Union[...]` without importing `Union` and without postponed annotations. It also removes exports still imported by unchanged `fastapi/_compat/__init__.py`. The agent spent all 24 calls and ran no import smoke, repository test, or final diff review. The S046 import-graph guard did not activate because no module was deleted or moved. The verifier log is empty, so the exact first hidden traceback line is unavailable.

### fastapi_15763

The exact official failure cause is **unknown** because the verifier log is empty. Two malformed `edit_file` calls preceded the first production edit. The first edit changed the repro outcome to 404 and was insufficient. A second semantic edit was made, but the post-edit test was rejected after the 24-call budget was exhausted. There is no final repro, repository test, compile check, or diff review.

### requests_7328

The exact official failure cause is **unknown** because the verifier log is empty. Reproductions used plain `python3 reproduce_issue.py` without `PYTHONPATH=src`, so they exercised the installed package rather than the edited source tree. The production edit was never validated against the target checkout.

### rich_3063

The submitted diff contains only `reproduce_issue.py` and no production-code edit. There were zero `edit_file` calls and no repository tests or diff review. The scratch script caught `AssertionError`, producing a false-green exit 0 while stderr still showed the assertion. The frozen baseline's real `rich/markup.py` patch officially passed, verifying elimination of this confirmed no-production-fix condition.

### requests_7309

The production patch removes `no_equals` while four unchanged original tests require `"no_equals": True`. The agent changed test expectations locally and obtained 206 passes on the mutated suite, but the submission contained only source. Exact-base clean replay remains **4 failed, 202 passed, 13 skipped**, confirming non-elimination.

## Mechanism audit

The guard was strictly relevant to 0/6 predictions: no final prediction deleted, renamed, or moved a module. It was semantically relevant only to `fastapi_14609`, but the complete sequence (old-name grep plus import/compile smoke) ran 0/6 times. Pre-submit `git diff --check` also ran 0/6 times.

The only PASS began its production edit at call 8. Four FAILs began at calls 10–12/11 or never edited production code. In `fastapi_14609`, a required correction at call 25 was rejected with `BudgetExceeded`.

## Export boundary

Raw exported patch strings were preserved. Their truncation/missing terminal newline is a post-verdict evidence defect, not a demonstrated cause of official FAIL. Reconstructed copies remain separate and cannot replace raw evidence.

## Decision

No repeat GPU run was launched. The next single ablation is a pre-edit call cap: after call 8, block new read/search/reproducer actions until one production `edit_file` attempt; after a schema error, allow one immediate retry. Verification reserve, import guard, raw-export changes, graph/RAG/LoRA remain separate. CPU compile, smoke, regression, ZIP CRC/root `agent.yaml`, SHA-256, and independent package audit are required before any official run.
