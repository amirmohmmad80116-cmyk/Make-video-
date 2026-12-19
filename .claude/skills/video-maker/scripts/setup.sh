#!/usr/bin/env bash
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$repo_root"

if ! command -v apt-get >/dev/null 2>&1; then
  echo "این اسکریپت برای Ubuntu/Debian است؛ وابستگی‌های سیستم را متناسب با توزیع خود نصب کنید."
  exit 1
fi

if [[ "$(id -u)" -eq 0 ]]; then
  apt_get=(apt-get)
elif command -v sudo >/dev/null 2>&1; then
  apt_get=(sudo apt-get)
else
  echo "برای نصب وابستگی‌های سیستم به دسترسی root یا sudo نیاز است."
  exit 1
fi

"${apt_get[@]}" update
"${apt_get[@]}" install -y \
  build-essential \
  ffmpeg \
  fonts-noto-core \
  libcairo2-dev \
  libpango1.0-dev \
  pkg-config \
  python3-dev \
  python3-venv

python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install manim

echo
echo "نصب کامل شد. بررسی محیط:"
./.claude/skills/video-maker/scripts/check_environment.sh
