#!/usr/bin/env python3
import argparse
import os
import time
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a video with Gemini/Veo")
    parser.add_argument("--prompt", required=True, help="Video generation prompt")
    parser.add_argument("--output", default="output/gemini-video.mp4")
    parser.add_argument(
        "--model",
        default=os.getenv("GEMINI_VIDEO_MODEL", "veo-3.1-generate-preview"),
    )
    parser.add_argument("--poll-seconds", type=float, default=10.0)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("GEMINI_API_KEY is not set")

    try:
        from google import genai
    except ImportError as exc:
        raise SystemExit(
            "google-genai is not installed; run: python -m pip install google-genai"
        ) from exc

    client = genai.Client(api_key=api_key)
    operation = client.models.generate_videos(
        model=args.model,
        prompt=args.prompt,
    )

    while not operation.done:
        time.sleep(args.poll_seconds)
        operation = client.operations.get(operation)

    if getattr(operation, "error", None):
        raise SystemExit(f"Video generation failed: {operation.error}")

    videos = getattr(operation.response, "generated_videos", None)
    if not videos:
        raise SystemExit("The API returned no generated video")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    videos[0].video.save(str(output))
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
