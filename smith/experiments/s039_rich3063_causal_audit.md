# S039 — rich_3063 official regression causal audit

Paired official runs: baseline 45332756251 (PASS) vs S023 46201097887 (FAIL).

## baseline

- Official resolved: True; test exit: 0; duration: 591.6551050510002; tool calls: 23.
- Raw agent_patch SHA-256: \`faeed148d6a2f84253fd0d72fcad2c803d04e38db66b39ab53ad4e028235d220\`.
- Patch files: debug_escape.py, repro.py, rich/markup.py; additions 36; deletions 2.
- Production edit events on rich/markup.py: \`[{"t": 281.2720959186554, "tool": "edit_file", "file": "rich/markup.py", "status": "unknown", "error": "Invoking `edit_file()` failed as the following mandatory input parameters are not present:\nold_string\nYou could retry calling this tool, but it is IMPORTANT for"}, {"t": 292.83177757263184, "tool": "edit_file", "file": "rich/markup.py", "status": "unknown", "error": "Invoking `edit_file()` failed as the following mandatory input parameters are not present:\nold_string\nYou could retry calling this tool, but it is IMPORTANT for"}, {"t": 304.8984818458557, "tool": "edit_file", "file": "rich/markup.py", "status": "unknown", "error": "Invoking `edit_file()` failed as the following mandatory input parameters are not present:\nold_string\nYou could retry calling this tool, but it is IMPORTANT for"}, {"t": 387.10484862327576, "tool": "edit_file", "file": "rich/markup.py", "status": "error", "error": "Failed to replace: old_string not found. Ensure you're not escaping content incorrectly and check whitespace, indentation, and context."}, {"t": 397.0181210041046, "tool": "edit_file", "file": "rich/markup.py", "status": "ok", "error": ""}, {"t": 406.00245118141174, "tool": "edit_file", "file": "rich/markup.py", "status": "ok", "error": ""}]\`.

## s023

- Official resolved: False; test exit: 1; duration: 434.8835925819999; tool calls: 24.
- Raw agent_patch SHA-256: \`c6a333c8303df1205f2c35cd1765b16413f5a2b5e88d2fded924fe02cb041dda\`.
- Patch files: reproduce_issue.py, rich/markup.py; additions 54; deletions 0.
- Production edit events on rich/markup.py: \`[{"t": 275.0857584476471, "tool": "edit_file", "file": "rich/markup.py", "status": "ok", "error": ""}]\`.

## Exact production-patch comparison

- Baseline production patch: [s039_rich3063_baseline_production.patch](s039_rich3063_baseline_production.patch)
- S023 production patch: [s039_rich3063_s023_production.patch](s039_rich3063_s023_production.patch)
- Exact delta: [s039_rich3063_patch_delta.diff](s039_rich3063_patch_delta.diff)

## Causality status

The first confirmed evaluator-level failure is the official non-zero test exit in S023. A semantic root cause is only confirmed if the log excerpt identifies the failing test/assertion; otherwise it remains missing evidence, not a hypothesis.
