# S045 — requests_7309 exact-base CPU replay

Base: psf/requests 7407309c8a8a73aa2f4337184025d440bbedab7a.
Recovered exported production copies (terminal newline plus git --recount) passed git apply --check on separate clean worktrees; these are not byte-exact raw patches.
Same command: python -m pytest -q tests/test_utils.py.

- Baseline CPU exit: 4; log SHA-256: ddad0501603501f82ab84e4040b3c34cfad060f13600bac69fa00a765ba7635b.
- S041 CPU exit: 4; log SHA-256: d39e5fc4e49541cf6008ba90c4daff2931acd6c8a8c63000194850431940a2b5.

## Baseline tail

~~~text
[2026-11-29 07:25:30,601] WARNING in core: flasgger is not installed; serving the static landing page at / and skipping the Swagger UI and /spec.json.
ImportError while loading conftest '/home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-baseline/tests/conftest.py'.
requests-baseline/tests/conftest.py:12: in <module>
    from requests.compat import urljoin
requests-baseline/src/requests/__init__.py:43: in <module>
    import urllib3
E   ModuleNotFoundError: No module named 'urllib3'

~~~

## S041 tail

~~~text
[2026-11-29 07:25:30,846] WARNING in core: flasgger is not installed; serving the static landing page at / and skipping the Swagger UI and /spec.json.
ImportError while loading conftest '/home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-s041/tests/conftest.py'.
requests-s041/tests/conftest.py:12: in <module>
    from requests.compat import urljoin
requests-s041/src/requests/__init__.py:43: in <module>
    import urllib3
E   ModuleNotFoundError: No module named 'urllib3'

~~~

CPU public-test replay only; not an official evaluator result.
