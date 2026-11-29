# S045 — requests_7309 exact-base CPU replay

Base: psf/requests 7407309c8a8a73aa2f4337184025d440bbedab7a.
Recovered exported production copies (terminal newline plus git --recount) passed git apply --check on separate clean worktrees; these are not byte-exact raw patches.
Same command: python -m pytest -q tests/test_utils.py.

- Baseline CPU exit: 4; log SHA-256: acb431659ce57d7030aad82cde81b8ecce2f6a45d9a56955b6847d1d748aa6a4.
- S041 CPU exit: 4; log SHA-256: 317ff9cd778d7bb80cca1fb4c196e401d8b1f5978ed69066f2efd2f43eb93b49.

## Baseline tail

~~~text
[2026-11-29 07:24:43,893] WARNING in core: flasgger is not installed; serving the static landing page at / and skipping the Swagger UI and /spec.json.
ImportError while loading conftest '/home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-baseline/tests/conftest.py'.
requests-baseline/tests/conftest.py:12: in <module>
    from requests.compat import urljoin
E   ModuleNotFoundError: No module named 'requests'

~~~

## S041 tail

~~~text
[2026-11-29 07:24:44,279] WARNING in core: flasgger is not installed; serving the static landing page at / and skipping the Swagger UI and /spec.json.
ImportError while loading conftest '/home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-s041/tests/conftest.py'.
requests-s041/tests/conftest.py:12: in <module>
    from requests.compat import urljoin
E   ModuleNotFoundError: No module named 'requests'

~~~

CPU public-test replay only; not an official evaluator result.
