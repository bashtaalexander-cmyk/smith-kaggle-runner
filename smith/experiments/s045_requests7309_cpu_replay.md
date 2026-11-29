# S045 — requests_7309 exact-base CPU replay

Base: psf/requests 7407309c8a8a73aa2f4337184025d440bbedab7a.
Recovered exported production copies (terminal newline plus git --recount) passed git apply --check on separate clean worktrees; these are not byte-exact raw patches.
Same command: python -m pytest -q tests/test_utils.py.

- Baseline CPU exit: 1; log SHA-256: 9df8a68ac772f034c51378472e9af13dfe9f8a97dd9c2ea0b43ec6b49551444d.
- S041 CPU exit: 1; log SHA-256: a50082ac3ed94db557dad3c83ae8e4255ba88a9d5cd6ac5528d703cbd3757d54.

## Baseline tail

~~~text
ry2=something_else" ; no_equals ',
                (
                    "multipart/form-data",
                    {
                        "boundary": "something",
                        "boundary2": "something_else",
                        "no_equals": True,
                    },
                ),
            ),
            ("application/json ; ; ", ("application/json", {})),
        ),
    )
    def test__parse_content_type_header(value, expected):
>       assert _parse_content_type_header(value) == expected
E       AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
E         
E         At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
E         
E         Full diff: (-: missing in left side, +: extra in left side)
E           (
E               'multipart/form-data',
E               {
E                   'boundary': 'something',
E                   'boundary2': 'something_else',
E         -         'no_equals': True,
E               },
E           )

requests-baseline/tests/test_utils.py:637: AssertionError
=============================== warnings summary ===============================
tests/test_utils.py::TestContentEncodingDetection::test_none
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<meta charset="UTF-8">]
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<meta http-equiv="Content-type" content="text/html;charset=UTF-8">]
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<meta http-equiv="Content-type" content="text/html;charset=UTF-8" />]
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<?xml version="1.0" encoding="UTF-8"?>]
tests/test_utils.py::TestContentEncodingDetection::test_precedence
  /home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-baseline/src/requests/utils.py:484: DeprecationWarning: In requests 3.0, get_encodings_from_content will be removed. For more information, please see the discussion on issue #2266. (This warning should only appear once.)
    warnings.warn(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED requests-baseline/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; boundary2='something_else' ; no_equals -expected4] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
FAILED requests-baseline/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; boundary2="something_else" ; no_equals -expected5] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
FAILED requests-baseline/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; 'boundary2=something_else' ; no_equals -expected6] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
FAILED requests-baseline/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; "boundary2=something_else" ; no_equals -expected7] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
4 failed, 202 passed, 13 skipped, 6 warnings in 0.29s

~~~

## S041 tail

~~~text
ry = something ; "boundary2=something_else" ; no_equals ',
                (
                    "multipart/form-data",
                    {
                        "boundary": "something",
                        "boundary2": "something_else",
                        "no_equals": True,
                    },
                ),
            ),
            ("application/json ; ; ", ("application/json", {})),
        ),
    )
    def test__parse_content_type_header(value, expected):
>       assert _parse_content_type_header(value) == expected
E       AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
E         
E         At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
E         
E         Full diff: (-: missing in left side, +: extra in left side)
E           (
E               'multipart/form-data',
E               {
E                   'boundary': 'something',
E                   'boundary2': 'something_else',
E         -         'no_equals': True,
E               },
E           )

requests-s041/tests/test_utils.py:637: AssertionError
=============================== warnings summary ===============================
tests/test_utils.py::TestContentEncodingDetection::test_none
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<meta charset="UTF-8">]
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<meta http-equiv="Content-type" content="text/html;charset=UTF-8">]
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<meta http-equiv="Content-type" content="text/html;charset=UTF-8" />]
tests/test_utils.py::TestContentEncodingDetection::test_pragmas[<?xml version="1.0" encoding="UTF-8"?>]
tests/test_utils.py::TestContentEncodingDetection::test_precedence
  /home/runner/work/smith-kaggle-runner/smith-kaggle-runner/requests-s041/src/requests/utils.py:484: DeprecationWarning: In requests 3.0, get_encodings_from_content will be removed. For more information, please see the discussion on issue #2266. (This warning should only appear once.)
    warnings.warn(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED requests-s041/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; boundary2='something_else' ; no_equals -expected4] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
FAILED requests-s041/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; boundary2="something_else" ; no_equals -expected5] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
FAILED requests-s041/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; 'boundary2=something_else' ; no_equals -expected6] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
FAILED requests-s041/tests/test_utils.py::test__parse_content_type_header[multipart/form-data; boundary = something ; "boundary2=something_else" ; no_equals -expected7] - AssertionError: assert ('multipart/f...ething_else'}) == ('multipart/f...quals': True})
  
  At index 1 diff: {'boundary': 'something', 'boundary2': 'something_else'} != {'boundary': 'something', 'boundary2': 'something_else', 'no_equals': True}
  
  Full diff: (-: missing in left side, +: extra in left side)
    (
        'multipart/form-data',
        {
            'boundary': 'something',
            'boundary2': 'something_else',
  -         'no_equals': True,
        },
    )
4 failed, 202 passed, 13 skipped, 6 warnings in 0.26s

~~~

CPU public-test replay only; not an official evaluator result.
