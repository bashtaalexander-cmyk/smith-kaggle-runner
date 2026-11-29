# S040 — rich_3063 exact-base CPU replay

Base repository: Textualize/rich
Base commit: 368e8ad77c95a6bef8f9d332039091d1417296bc
Test command for both arms: python -m pytest -q tests/test_markup.py

Both production patches passed git apply --check on the exact clean base.

## Results

- Official-PASS baseline patch CPU exit: 0
- Official-FAIL S023 patch CPU exit: 1
- Baseline log SHA-256: 168bb88573b44876966c64ec2dc2b9e030fc7635ca0b18538678f1c492c97ea2
- S023 log SHA-256: e89dae7d72f0a4a01c4a3c3517e25441e7fddc989bcfbf2323f8dc8329e5be10

## Baseline tail

~~~text
....................                                                     [100%]
20 passed in 0.11s

~~~

## S023 tail

~~~text
..FF................                                                     [100%]
=================================== FAILURES ===================================
_________________________________ test_escape __________________________________

    def test_escape():
        # Potential tags
        assert escape("foo[bar]") == r"foo\[bar]"
>       assert escape(r"foo\[bar]") == r"foo\\\[bar]"
E       AssertionError: assert 'foo\\\\\\\\\\[bar]' == 'foo\\\\\\[bar]'
E         
E         - foo\\\[bar]
E         + foo\\\\\[bar]
E         ?    ++

rich-s023/tests/test_markup.py:33: AssertionError
______________________________ test_render_escape ______________________________

    def test_render_escape():
        console = Console(width=80, color_system=None)
        console.begin_capture()
        console.print(
            escape(r"[red]"), escape(r"\[red]"), escape(r"\\[red]"), escape(r"\\\[red]")
        )
        result = console.end_capture()
        expected = r"[red] \[red] \\[red] \\\[red]" + "\n"
>       assert result == expected
E       AssertionError: assert '[red] \\\\[r...\\\\\\[red]\n' == '[red] \\[red...\\\\\\[red]\n'
E         
E         - [red] \[red] \\[red] \\\[red]
E         + [red] \\[red] \\\\[red] \\\\\\[red]

rich-s023/tests/test_markup.py:55: AssertionError
=========================== short test summary info ============================
FAILED rich-s023/tests/test_markup.py::test_escape - AssertionError: assert 'foo\\\\\\\\\\[bar]' == 'foo\\\\\\[bar]'
  
  - foo\\\[bar]
  + foo\\\\\[bar]
  ?    ++
FAILED rich-s023/tests/test_markup.py::test_render_escape - AssertionError: assert '[red] \\\\[r...\\\\\\[red]\n' == '[red] \\[red...\\\\\\[red]\n'
  
  - [red] \[red] \\[red] \\\[red]
  + [red] \\[red] \\\\[red] \\\\\\[red]
2 failed, 18 passed in 0.12s

~~~

This is a CPU replay of public repository tests, not an official swegemma.Evaluator result.
