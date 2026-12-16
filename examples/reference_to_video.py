"""Legacy Kling v4 multimodal reference-to-video example via BeatAPI (kling-v4)."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from client import create_task, wait_for_task

if __name__ == "__main__":
    ref_image = os.environ.get("REF_IMAGE_URL", "").strip()
    if not ref_image:
        raise SystemExit(
            "Set REF_IMAGE_URL to a public HTTPS PNG/JPEG URL "
            "(or upload a local file via POST https://api.beatapi.io/v1/files)."
        )
    # Note: reference_images is supported on legacy kling-v4 / kling-v4-flash.
    # For Kling 4.5 Preview (kling-v4.5-preview), use first/last frames via images[].
    payload = {
        "model": "kling-v4",
        "prompt": "Keep subject appearance from @image_1 consistent as they walk through a sunlit market.",
        "reference_images": [ref_image],
        "duration": 5,
        "resolution": "720p",
        "aspect_ratio": "16:9",
    }
    task = create_task(payload)
    print("Submitted:", task["id"])
    print(json.dumps(wait_for_task(task["id"]), indent=2))
