#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 3 ]]; then
  echo "استفاده: render.sh scene.py SceneName output/result.mp4 [preview|final]"
  exit 1
fi

scene_file="$1"
scene_name="$2"
output_file="$3"
mode="${4:-final}"
repo_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$repo_root"

if [[ -x "$repo_root/.venv/bin/manim" ]]; then
  manim="$repo_root/.venv/bin/manim"
elif command -v manim >/dev/null 2>&1; then
  manim="$(command -v manim)"
else
  echo "Manim نصب نیست؛ ابتدا setup.sh را اجرا کنید."
  exit 1
fi

mkdir -p "$(dirname "$output_file")" media output

if [[ "$mode" == "preview" ]]; then
  "$manim" -qp -r 540,960 --fps 30 --format mp4 "$scene_file" "$scene_name"
else
  "$manim" -qh -r 1080,1920 --fps 30 --format mp4 "$scene_file" "$scene_name"
fi

rendered_file="$(find media/videos -type f -name "${scene_name}.mp4" -printf '%T@ %p\n' 2>/dev/null | sort -rn | head -n 1 | cut -d' ' -f2-)"

if [[ -z "$rendered_file" ]]; then
  echo "خروجی Manim پیدا نشد"
  exit 1
fi

cp "$rendered_file" "$output_file"

ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate,duration \
  -of default=noprint_wrappers=1 "$output_file"
