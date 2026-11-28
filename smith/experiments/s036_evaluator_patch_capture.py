"""Capture raw evaluator results in a new notebook without altering verdicts."""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import tempfile

CAPTURE_SOURCE = '''def capture_smith_patch(result, task_id, output):
    import hashlib
    import json
    import os
    import re
    import tempfile
    from pathlib import Path

    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", task_id):
        raise ValueError("invalid task ID")
    raw = result.agent_patch
    if raw is not None and not isinstance(raw, str):
        raise TypeError("evaluator patch must be a string or None")
    record = {
        "task_id": task_id,
        "agent_patch": raw,
        "patch_sha256": None if raw is None else hashlib.sha256(raw.encode("utf-8")).hexdigest(),
    }
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    target = output / (task_id + ".json")
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(record, stream, ensure_ascii=True)
            stream.write("\\n")
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.link(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)
'''


def instrument(source):
    """Insert capture just before the one existing production export assignment."""
    marker = 'capture_smith_patch(result, task.instance_id, WORKING_DIR / "raw_agent_patches")'
    if "capture_smith_patch" in source:
        raise ValueError("capture already present")
    tree = ast.parse(source)
    matches = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "patch" for target in node.targets)
        and any(
            isinstance(field, ast.Attribute) and field.attr == "agent_patch"
            and isinstance(field.value, ast.Name) and field.value.id == "result"
            for field in ast.walk(node.value)
        )
    ]
    if len(matches) != 1:
        raise ValueError(f"expected one result.agent_patch export, observed {len(matches)}")
    index = matches[0].lineno - 1
    lines = source.splitlines(keepends=True)
    line = lines[index]
    indent = re.match(r"[ \t]+", line)
    if not indent or not line.lstrip().startswith("patch "):
        raise ValueError("expected an indented, standalone patch assignment")
    lines.insert(index, indent.group() + marker + "\n")
    result = CAPTURE_SOURCE + "\n\n" + "".join(lines)
    compile(result, "<instrumented evaluator cell>", "exec")
    return result


def self_test():
    import subprocess
    from types import SimpleNamespace

    fixture = (
        "outputs = []\n"
        "for task, result in pairs:\n"
        "    patch = (result.agent_patch or '').strip()\n"
        "    outputs.append((result.resolved, patch))\n"
    )
    patches = (None, "", " \r\n", "@@\r\n x\r\n \r\n", "+é漢字\n")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        examples = [(SimpleNamespace(instance_id=f"task-{i}"),
                     SimpleNamespace(agent_patch=p, resolved=bool(i % 2)))
                    for i, p in enumerate(patches)]
        state = {"WORKING_DIR": root, "pairs": examples}
        before = dict(state)
        exec(fixture, before)
        instrumented = instrument(fixture)
        exec(instrumented, state)
        assert state["outputs"] == before["outputs"]
        for i, patch in enumerate(patches):
            record = json.loads((root / "raw_agent_patches" / f"task-{i}.json").read_bytes())
            assert record["agent_patch"] == patch
            assert record["patch_sha256"] == (
                None if patch is None else hashlib.sha256(patch.encode()).hexdigest()
            )
        for invalid in ("x = 1", fixture + fixture, instrumented):
            try:
                instrument(invalid)
            except ValueError:
                continue
            raise AssertionError("invalid notebook cell accepted")
        try:
            exec(instrumented, state)
        except FileExistsError:
            pass
        else:
            raise AssertionError("existing evidence was overwritten")

        repo = root / "repo"
        repo.mkdir()

        def git(*args, input=None):
            return subprocess.run(
                ["git", "-C", str(repo), *args], input=input, capture_output=True,
                check=True,
            ).stdout

        git("init", "-q")
        sample = repo / "sample.txt"
        sample.write_bytes(b"first\nold\n\n")
        git("add", "sample.txt")
        git("-c", "user.name=SMITH test", "-c", "user.email=smith@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
        revision = git("rev-parse", "HEAD")
        sample.write_bytes(b"first\nnew\n\n")
        generated = git("diff", "--no-ext-diff", "--no-color", "--", "sample.txt")
        assert generated.endswith(b" \n")
        git("restore", "sample.txt")
        assert git("rev-parse", "HEAD") == revision
        assert not git("status", "--porcelain")
        pair = (SimpleNamespace(instance_id="exact-base"),
                SimpleNamespace(agent_patch=generated.decode(), resolved=True))
        exec(instrumented, {"WORKING_DIR": root, "pairs": [pair]})
        record = json.loads((root / "raw_agent_patches" / "exact-base.json").read_bytes())
        replay = record["agent_patch"].encode()
        assert replay == generated
        git("apply", "--check", "--index", "-", input=replay)
        assert not git("status", "--porcelain")
        print("CPU: synthetic exact-base git apply --check --index succeeded")
    print("CPU: 5 exact patch/SHA checks, existing output identical, 3 invalid cells refused, duplicate refused")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("source", type=Path, nargs="?")
    parser.add_argument("destination", type=Path, nargs="?")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if args.source is None or args.destination is None:
        parser.error("provide source and new destination notebook paths")
    notebook = json.loads(args.source.read_bytes())
    cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"
             and "Evaluator(" in "".join(cell["source"])]
    if len(cells) != 1:
        raise ValueError(f"expected one Evaluator cell, observed {len(cells)}")
    cells[0]["source"] = instrument("".join(cells[0]["source"])).splitlines(keepends=True)
    with args.destination.open("x", encoding="utf-8") as stream:
        json.dump(notebook, stream, ensure_ascii=True)
        stream.write("\n")


if __name__ == "__main__":
    main()
