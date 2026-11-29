# S046 import-graph guard — CPU validation

Frozen source arm: official 2/6 edit-arguments baseline, run 45332756251.

Single agent delta: after deleting, renaming or moving a module, search tracked imports for the old module name and run one package import/compile smoke before submit. This directly addresses the confirmed fastapi_14609 broken import graph without changing search policy, edit schema, model, tools or budgets.

CPU validation is performed by s046_verify_candidate.py: exact prompt-delta assertion, guard-once assertion, edit schema preservation, ZIP CRC and root agent.yaml.

All checks exited 0. Candidate ZIP SHA-256: dfecf3f29bda6d7017890cfd7ebd06e875a7d45d7e7151e9ce83016e03b8c546.

This is not an official evaluator result.
