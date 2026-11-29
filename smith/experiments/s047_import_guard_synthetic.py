from __future__ import annotations

import hashlib
import json
import os
import pathlib
import subprocess
import sys
import tempfile


def run(cwd: pathlib.Path, *args: str) -> dict[str, object]:
    completed = subprocess.run(
        args,
        cwd=cwd,
        text=True,
        capture_output=True,
        env={**os.environ, "PYTHONPATH": str(cwd)},
    )
    return {
        "argv": list(args),
        "exit": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }


with tempfile.TemporaryDirectory() as tmp:
    root = pathlib.Path(tmp)
    pkg = root / "demo_pkg"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("from .removed import VALUE\n")
    (pkg / "removed.py").write_text("VALUE = 1\n")

    before_import = run(root, sys.executable, "-c", "import demo_pkg")
    assert before_import["exit"] == 0

    (pkg / "removed.py").unlink()
    stale_grep = run(root, "grep", "-R", "-n", "--include=*.py", "removed", "demo_pkg")
    stale_import = run(root, sys.executable, "-c", "import demo_pkg")
    assert stale_grep["exit"] == 0
    assert stale_import["exit"] != 0
    assert "demo_pkg.removed" in str(stale_import["stderr"])

    (pkg / "__init__.py").write_text("VALUE = 1\n")
    fixed_grep = run(root, "grep", "-R", "-n", "--include=*.py", "removed", "demo_pkg")
    fixed_import = run(root, sys.executable, "-c", "import demo_pkg")
    assert fixed_grep["exit"] == 1
    assert fixed_import["exit"] == 0

    (pkg / "__init__.py").write_text("import dependency_not_installed_for_smith_test\n")
    dependency_import = run(root, sys.executable, "-c", "import demo_pkg")
    assert dependency_import["exit"] != 0
    missing = "dependency_not_installed_for_smith_test"
    assert missing in str(dependency_import["stderr"])
    local_candidate = pkg / f"{missing}.py"
    classification = "missing_local_module" if local_candidate.exists() else "missing_third_party_dependency"
    assert classification == "missing_third_party_dependency"

    evidence = {
        "before_import": before_import,
        "stale_grep": stale_grep,
        "stale_import": stale_import,
        "fixed_grep": fixed_grep,
        "fixed_import": fixed_import,
        "dependency_import": dependency_import,
        "dependency_classification": classification,
    }

out = pathlib.Path(__file__).with_name("s047_import_guard_synthetic.json")
out.write_text(json.dumps(evidence, indent=2))
print(f"evidence={out}")
print(f"sha256={hashlib.sha256(out.read_bytes()).hexdigest()}")
print("checks=stale_grep_detected,actual_import_failed,fixed_import_passed,third_party_distinguished")
