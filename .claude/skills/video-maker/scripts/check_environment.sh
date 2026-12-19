#!/usr/bin/env bash
set -euo pipefail

missing=0

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 پیدا نشد"
  missing=1
fi

repo_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
if [[ -x "$repo_root/.venv/bin/python" ]]; then
  python="$repo_root/.venv/bin/python"
else
  python="$(command -v python3 || true)"
fi

if [[ -z "$python" ]] || ! "$python" -c "import manim" >/dev/null 2>&1; then
  echo "پکیج manim نصب نیست"
  missing=1
else
  echo "Manim: آماده"
fi

if ! command -v ffprobe >/dev/null 2>&1; then
  echo "ffprobe پیدا نشد"
  missing=1
fi

if command -v fc-list >/dev/null 2>&1; then
  font_families="$(fc-list : family 2>/dev/null || true)"
  if grep -qi "Vazirmatn" <<< "$font_families"; then
    echo "Vazirmatn: آماده"
  elif grep -qi "Noto Sans Arabic" <<< "$font_families"; then
    echo "Noto Sans Arabic: آماده"
  else
    echo "فونت فارسی پیشنهادی پیدا نشد؛ یکی از Vazirmatn یا Noto Sans Arabic را نصب کنید"
  fi
fi

exit "$missing"
