# S045 — requests_7309 exact-base CPU replay

Base: psf/requests 7407309c8a8a73aa2f4337184025d440bbedab7a.
Recovered exported production copies (terminal newline plus git --recount) passed git apply --check on separate clean worktrees; these are not byte-exact raw patches.
Same command: python -m pytest -q tests/test_utils.py.

- Baseline CPU exit: 4; log SHA-256: ee556ee997270aaafce030f480c09d157bd125dc050e52a63d24b55cb7bbd0c5.
- S041 CPU exit: 4; log SHA-256: d1b1a8f2f603997ed31eb768a2a12db420198d61749b1c3dd27329cabacbf381.

## Baseline tail

~~~text
[2026-11-29 07:23:44,773] WARNING in core: flasgger is not installed; serving the static landing page at / and skipping the Swagger UI and /spec.json.
ImportError while loading conftest '/home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-baseline/tests/conftest.py'.
requests-baseline/tests/conftest.py:12: in <module>
    from requests.compat import urljoin
E   ModuleNotFoundError: No module named 'requests'

~~~

## S041 tail

~~~text
[2026-11-29 07:23:44,964] WARNING in core: flasgger is not installed; serving the static landing page at / and skipping the Swagger UI and /spec.json.
ImportError while loading conftest '/home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-s041/tests/conftest.py'.
requests-s041/tests/conftest.py:12: in <module>
    from requests.compat import urljoin
E   ModuleNotFoundError: No module named 'requests'

~~~

CPU public-test replay only; not an official evaluator result.
