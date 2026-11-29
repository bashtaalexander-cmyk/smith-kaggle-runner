from __future__ import annotations

import hashlib
import pathlib
import zipfile

HERE = pathlib.Path(__file__).parent
ROOT = HERE / "s046_import_graph_guard"
SYSTEM = (ROOT / "system.md").read_text()
BASELINE = (
    "Fix the reported software behavior in the local repository. Use the issue's own symbols and paths to locate the implementation. "
    "Search tracked code once with git grep, then read short relevant ranges. If the report is underspecified, inspect the nearest existing "
    "implementation or automation before choosing a minimal change. Once the mechanism is clear, edit immediately. Use workspace-relative paths. "
    "For edit_file send a valid JSON object with exactly filepath, old_string and new_string. Copy the old text exactly from a short read, set both "
    "strings explicitly, and verify JSON escaping for quotes and backslashes before calling. If the call reports missing arguments, rebuild the entire "
    "object from the tool schema before retrying once. Review git diff --check and the actual diff. Run at most one narrow existing regression test if "
    "feasible. Submit promptly after verification. Leave test fixtures, generated files and scratch files out of the patch. Keep tool output short.\n"
)
INSERT = (
    "If you delete, rename or move a module, before submit use git grep for its old module name in tracked imports and run one narrow package import "
    "or compile smoke; do not submit while a tracked import still references the removed module. "
)
assert SYSTEM == BASELINE.replace("Review git diff --check", INSERT + "Review git diff --check")
assert SYSTEM.count("If you delete, rename or move a module") == 1
assert "exactly filepath, old_string and new_string" in SYSTEM
assert "git grep for its old module name" in SYSTEM
assert "package import or compile smoke" in SYSTEM

zip_path = HERE / "smith_s046_import_graph_guard.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
    for name in ("agent.yaml", "system.md", "eval_config.yaml", "README.md"):
        archive.write(ROOT / name, name)
with zipfile.ZipFile(zip_path) as archive:
    assert archive.testzip() is None
    assert set(archive.namelist()) == {"agent.yaml", "system.md", "eval_config.yaml", "README.md"}
    assert archive.read("agent.yaml").startswith(b"name:")
print(f"candidate={zip_path}")
print(f"sha256={hashlib.sha256(zip_path.read_bytes()).hexdigest()}")
print("checks=exact_single_delta,edit_schema_preserved,conditional_import_guard,zip_crc,root_agent_yaml")
