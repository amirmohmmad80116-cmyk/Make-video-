---
name: gemini-video
description: Produce video prompts and render generated videos with Gemini/Veo. Use when the user asks for AI-generated or text-to-video content, prompt enhancement for Gemini video models, or a Gemini video workflow.
---

# Gemini Video

## Workflow

1. Confirm the target format: language, aspect ratio, duration, resolution, tone, and whether there is a source image.
2. Turn the user's idea into a concise production prompt. Include subject, action, camera movement, lighting, environment, style, and what must not change.
3. Save the approved prompt in a text file if it will be reused.
4. Generate the video with the repository script or the approved Gemini/Veo API.
5. Inspect the output and iterate once with only the changes that materially improve it.

## Prompt structure

Write one coherent shot prompt:

- **Subject:** person, object, or scene
- **Action:** one clear action, not a list of unrelated events
- **Camera:** shot size and movement
- **Environment:** place, time, and atmosphere
- **Lighting:** natural or artificial lighting and direction
- **Style:** cinematic, documentary, animation, or illustration style
- **Constraints:** no text, no logos, no jump cuts, stable character identity

Example:

```text
A close-up of an ancient marble statue of Apollo at dawn, a single raven slowly crossing the frame,
cinematic camera push-in, soft warm side lighting, dusty museum interior, realistic 35mm film,
natural motion, no subtitles, no added text, no logo.
```

## Generate

Set the API key and install the supported SDK:

```bash
export GEMINI_API_KEY="..."
python -m pip install google-genai
python scripts/generate_gemini_video.py \
  --prompt "A cinematic close-up of Apollo..." \
  --output output/apollo.mp4
```

Do not print or commit API keys. A missing key is a configuration error, not a reason to return fabricated output.

## Editing and safety

- Preserve the user's intended meaning and avoid adding claims that imply real footage.
- Keep historical or scientific statements labeled as interpretation or reconstruction.
- Do not generate deceptive political or impersonation content.
- Remove copyrighted characters, logos, or other protected elements unless the user has the necessary rights.
- When changing an existing video, prefer a reference image or an explicit continuation prompt.
