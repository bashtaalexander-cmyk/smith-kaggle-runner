# NEO pre-edit cap 8 — CPU package evidence

Date: 2026-11-29 (Europe/Paris)

## Scope

This is a separate NEO candidate. The frozen SMITH baseline and the existing NEO root files are unchanged.

The candidate differs from the NEO root prompt by exactly one sentence:

> Before a ninth tool call, attempt one production edit; after an edit_file argument error, allow only one immediate corrected retry before any further search, read, or reproducer action.

No verification-reserve, import-guard, raw-export, graph, RAG, LoRA, model, tool, evaluator-budget, or task-specific change is included.

## Artifact

- ZIP: `neo_31b_preedit8_candidate.zip`
- SHA-256: `6c87535e2d3acbd56b7cc2ba78a23ae1216f468fe0351204dc9d69785e9ed56f`
- Drive: https://drive.google.com/file/d/1qA7QE4WWXhvnKXztbehod8HMj5MkLqVb/view
- Root entries, in order: `agent.yaml`, `eval_config.yaml`, `system.md`
- Root `agent.yaml`: PASS
- ZIP CRC: PASS
- ZIP payload equals candidate source bytes: PASS
- Model ID: `gemma-4-31b-it-qat-w4a16-ct`
- Budget: `max_tool_calls: 24`, task timeout 180 s, verification timeout 180 s, max time 30 min

## CPU regression

Test SHA-256: `72782b30e0b8e673878c5299aafd743e1c0ab255f6e40f597a4007fb4069b111`

Results:

- PASS exact single prompt delta
- PASS ambiguous-match regression
- PASS invalid-argument immediate-retry regression
- PASS exact model and budget
- PASS ZIP CRC, root entries, and payload identity
- PASS Python compilation

## Independent audit

A second read-only audit recomputed ZIP SHA-256 and CRC, compared `agent.yaml` and `eval_config.yaml` byte-for-byte with the NEO root files, and verified that `system.md` contains exactly the declared sentence addition. All checks passed.

## Evidence basis

S046 official run `46295041763` scored 1/6. The only PASS began its production edit at call 8. Four FAILs began at calls 10–12/11 or never edited production code; `fastapi_14609` lost a required correction at call 25 to `BudgetExceeded`. The S046 import guard was strictly relevant to 0/6 final predictions and fully executed 0/6 times.

## Limitation and gate

This evidence proves only configuration isolation, syntax, regression clauses, packaging, and artifact identity. It does **not** prove that Gemma follows the sentence, perform Gemma 31B inference, or establish an official PASS.

No GPU run is authorized from this file alone. Coordinator approval, no-active-run check, fresh quota check, exact ZIP SHA verification, and one official paired run are required.
