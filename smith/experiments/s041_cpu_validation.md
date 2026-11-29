# S041 verification-integrity candidate — CPU validation

UTC: 2026-11-29

Frozen source arm: official 2/6 edit-arguments baseline, run 45332756251, commit e216cdfc24bc0a60c29f04702b7b579b913b8409.

Single agent change: an explicit integrity guard forbids editing existing tests/fixtures, requires `git diff --name-only -- tests` before trusting verification and before submit, restores only agent-modified existing test files, and reruns the narrow test against production-only changes.

No search, edit schema, model, tool, timeout or call-budget change.

CPU commands:

- `python -m py_compile s041_verify_candidate.py` — exit 0.
- `python s041_verify_candidate.py` — exit 0.
- ZIP CRC and root layout — PASS.
- Exact prompt-difference assertion — PASS.
- Existing edit_file schema wording preserved — PASS.

Candidate ZIP SHA-256: `7b3f232e3bb378c8ef47296aab5599369010d69cf75aff0b0ff7ba95b5a773d8`.

This is not an official swegemma.Evaluator result. The candidate is not promoted and the 2/6 baseline remains frozen.
