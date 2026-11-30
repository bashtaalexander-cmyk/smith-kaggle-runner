#!/usr/bin/env bash
set -euo pipefail
tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT
cp git_checkout_guard.py raw_patch_replay.py test_raw_patch_replay.py "$tmp_dir"/
(
  cd "$tmp_dir"
  python -m py_compile git_checkout_guard.py raw_patch_replay.py test_raw_patch_replay.py
  python -m unittest -v test_raw_patch_replay.py
)
