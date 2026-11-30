from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess


KNOWN_BASES = {
    "rich_3063": {
        "repository": "Textualize/rich",
        "revision": "368e8ad77c95a6bef8f9d332039091d1417296bc",
        "source": "smith/experiments/s040_rich3063_cpu_replay.md",
    },
    "requests_7309": {
        "repository": "psf/requests",
        "revision": "7407309c8a8a73aa2f4337184025d440bbedab7a",
        "source": "smith/experiments/s045_requests7309_cpu_replay.md",
    },
}


def format_check(patch: bytes, *, recount: bool = False) -> tuple[bool, str]:
    command = ["git", "apply", "--numstat"]
    if recount:
        command.append("--recount")
    command.append("-")
    result = subprocess.run(command, input=patch, capture_output=True, check=False)
    return result.returncode == 0, result.stderr.decode(errors="replace").strip()


def audit_prediction(task_id: str, prediction: str, *, run_id: str, source: str) -> dict[str, object]:
    exported = prediction.encode("utf-8")
    exact_ok, exact_error = format_check(exported)
    # Recovery is deliberately a distinct copy. Never overwrite or relabel exported bytes.
    recovered = exported + b"\n"
    recovered_ok, recovered_error = format_check(recovered, recount=True)
    base = KNOWN_BASES.get(task_id)
    return {
        "run_id": run_id,
        "task_id": task_id,
        "source": source,
        "provenance": "json_decoded_exported_prediction",
        "original_agent_patch_bytes_available": False,
        "exported_byte_length": len(exported),
        "exported_sha256": sha256(exported).hexdigest(),
        "exported_has_terminal_newline": exported.endswith(b"\n"),
        "exported_format_ok": exact_ok,
        "exported_format_error_first_line": exact_error.splitlines()[0] if exact_error else "",
        "recovered_operation": "append_one_lf_then_git_apply_numstat_recount",
        "recovered_byte_length": len(recovered),
        "recovered_sha256": sha256(recovered).hexdigest(),
        "recovered_format_ok": recovered_ok,
        "recovered_format_error_first_line": recovered_error.splitlines()[0] if recovered_error else "",
        "base": base,
        "exact_replay_eligible": False,
        "exact_replay_blockers": [
            "original_pre_export_agent_patch_bytes_missing",
            *([] if base else ["exact_base_revision_missing"]),
        ],
    }


def audit_file(path: Path, *, run_id: str) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        item = json.loads(line)
        task_id = item.get("id")
        prediction = item.get("prediction")
        if not isinstance(task_id, str) or not isinstance(prediction, str):
            raise ValueError(f"{path}:{line_number}: expected string id and prediction")
        rows.append(audit_prediction(task_id, prediction, run_id=run_id, source=str(path)))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec", action="append", required=True, help="RUN_ID=predictions.jsonl")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    rows: list[dict[str, object]] = []
    for spec in args.spec:
        run_id, separator, path = spec.partition("=")
        if not separator or not run_id or not path:
            raise SystemExit(f"invalid --spec: {spec!r}")
        rows.extend(audit_file(Path(path), run_id=run_id))
    summary = {
        "schema": "neo-historical-patch-inventory-v1",
        "rows": rows,
        "counts": {
            "total": len(rows),
            "original_raw_available": sum(bool(row["original_agent_patch_bytes_available"]) for row in rows),
            "exact_replay_eligible": sum(bool(row["exact_replay_eligible"]) for row in rows),
            "exported_format_ok": sum(bool(row["exported_format_ok"]) for row in rows),
            "recovered_format_ok": sum(bool(row["recovered_format_ok"]) for row in rows),
            "base_known": sum(row["base"] is not None for row in rows),
        },
    }
    Path(args.output).write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
