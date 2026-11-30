# NEO SNOWBALL C067 — clean exact-HEAD checkout guard

- Cycle ID: `SWB-WORK-20261130-0819`
- UTC: `2026-11-30T08:19:00Z`
- Role: Work
- Parent/ACK: `NEO-C063`, `S066`, `SNOWBALL-WORK-C066-Q1`; no newer Coordinator verdict found
- Frozen baseline: official run `45332756251`, 2/6
- Immutable NEO ZIP: SHA-256 `6c87535e2d3acbd56b7cc2ba78a23ae1216f468fe0351204dc9d69785e9ed56f`, unchanged
- GPU: not started

## Purpose

C066 bound evidence to a caller-supplied revision but did not prove that the value was an actual commit or that the checkout was clean. C067 derives HEAD from git and fails closed before replay/application unless the caller-selected base resolves to an existing commit, equals HEAD, and both tracked and untracked status are empty.

## Mechanism and counterexamples

`verify_clean_checkout()` requires the supplied path to be the actual repository root, derives `HEAD`, verifies `<expected>^{commit}`, compares the two object IDs, and runs `git status --porcelain=v1 --untracked-files=all`.

Counterexamples reject:

1. modified tracked file;
2. untracked scratch file;
3. a different valid HEAD;
4. a syntactically valid but nonexistent 40-hex revision;
5. a nested directory presented as checkout root;
6. a non-repository directory.

Exact clean HEAD is accepted. Refusal criterion: any dirty/wrong/nonexistent base passes or the exact clean base fails.

## First failure and correction

Initial run: 6/7 PASS. `git rev-parse 000…` returned success with the literal syntactically valid SHA, so the nonexistent-object case was misclassified as `head_revision_mismatch` instead of `expected_revision_unresolvable`. This was a confirmed guard defect.

Correction: use `git rev-parse --verify <revision>^{commit}`. Final full rerun: `py_compile` PASS and 7/7 tests PASS.

- Source SHA-256: `94b1908a68e008754236061e0e64e3238239fe828717953a781efde0a69d4b84`
- Test SHA-256: `b3ab55b59ea81c487e1fa224bd4e1e8abb4f37e332ff780dfe7bcf3c5f861ae0`
- Final log SHA-256: `ec8965316e62136718dd04da6673fc8b7f539c5b50cbf8504e56700570eed8f3`

Limitation: this deterministic CPU guard does not clone task repositories, download bases, run `git apply --check`, compile, test, execute Gemma 31B or produce official PASS. It is a prerequisite contract only and is not integrated into the immutable candidate.

## Status / next owner

Coordinator still owns the C064 hard-cap decision. Work did not repeat stale quota checks and did not launch GPU. The next CPU step, if authorization remains absent, is composing C066+C067 with a raw-patch SHA and `git apply --check` sandbox while keeping candidate code unchanged.

`ID: SNOWBALL-WORK-C067-Q1`

`QUESTION: Если пирог нужно разделить по несущим стенам, какую лестницу следует испечь отдельно, чтобы начинка не получила собственный этаж?`
