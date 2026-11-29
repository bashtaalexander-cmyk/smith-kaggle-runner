from __future__ import annotations

import hashlib
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CANDIDATE = ROOT / "neo_preedit8_candidate"
BASELINE_SYSTEM = (
    "Fix the reported behavior in the local repository. Start with a tracked-code search using the issue's most distinctive symbol or path. "
    "Read the smallest relevant source range and one caller or existing test when needed. Repeat a search only when you have a new symbol, path, or concrete hypothesis. "
    "Once you identify a plausible cause, make a minimal production edit early enough to verify it.\n\n"
    "Use workspace-relative paths. For edit_file use exactly filepath, old_string, and new_string. Read the exact old text first. "
    "If it is ambiguous, extend the context to a unique match. For an argument error, rebuild the full object once with explicit strings and correct JSON escaping. "
    "For a mismatch, reread the current file and update the old text before retrying.\n\n"
    "Reserve time and the last few calls for review, a focused test when feasible, and submission. Check git diff --check and inspect the actual diff. "
    "Prefer a test that distinguishes the old behavior from the intended behavior and also checks an ordinary input. If the test fails, correct the smallest implicated change and review the resulting diff. "
    "Keep generated and scratch files out of the patch. Submit the intended patch.\n"
)
DELTA = (
    " Before a ninth tool call, attempt one production edit; after an edit_file argument error, allow only one immediate corrected retry before any further search, read, or reproducer action."
)


def fail(message: str) -> None:
    raise AssertionError(message)


def main(zip_path: Path) -> None:
    system = (CANDIDATE / "system.md").read_text(encoding="utf-8")
    expected = BASELINE_SYSTEM.replace(
        "Once you identify a plausible cause, make a minimal production edit early enough to verify it.",
        "Once you identify a plausible cause, make a minimal production edit early enough to verify it." + DELTA,
        1,
    )
    if system != expected:
        fail("candidate must differ from NEO baseline by exactly the declared pre-edit sentence")

    # Regression: ambiguous matches must be resolved by expanding exact context.
    if "If it is ambiguous, extend the context to a unique match." not in system:
        fail("ambiguous-match guard missing")

    # Regression: invalid edit_file arguments get one corrected retry, not more search.
    required = [
        "use exactly filepath, old_string, and new_string",
        "rebuild the full object once",
        "allow only one immediate corrected retry",
    ]
    for phrase in required:
        if phrase not in system:
            fail(f"argument-recovery guard missing: {phrase}")

    agent = (CANDIDATE / "agent.yaml").read_text(encoding="utf-8")
    config = (CANDIDATE / "eval_config.yaml").read_text(encoding="utf-8")
    if "instruction: !include system.md" not in agent:
        fail("agent.yaml does not include root system.md")
    if "model: gemma-4-31b-it-qat-w4a16-ct" not in agent:
        fail("exact competition model id changed")
    if "max_tool_calls: 24" not in config:
        fail("tool-call budget changed")

    with zipfile.ZipFile(zip_path) as archive:
        names = archive.namelist()
        if names != ["agent.yaml", "eval_config.yaml", "system.md"]:
            fail(f"unexpected ZIP root entries: {names}")
        bad = archive.testzip()
        if bad is not None:
            fail(f"ZIP CRC failure: {bad}")
        for name in names:
            if archive.read(name) != (CANDIDATE / name).read_bytes():
                fail(f"ZIP payload mismatch: {name}")

    print("PASS exact_single_prompt_delta")
    print("PASS ambiguous_match_regression")
    print("PASS invalid_argument_immediate_retry_regression")
    print("PASS exact_model_and_budget")
    print("PASS zip_crc_root_and_payload")
    print(f"zip_sha256={hashlib.sha256(zip_path.read_bytes()).hexdigest()}")
    print("scope=CPU configuration/package regression only; not Gemma inference or official PASS")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: test_neo_preedit8.py ZIP_PATH")
    main(Path(sys.argv[1]))
