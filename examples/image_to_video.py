"""First-frame and first+last-frame image-to-video example for Kling 4.5 Preview via BeatAPI."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from client import DEFAULT_MODEL, create_task, wait_for_task

if __name__ == "__main__":
    first_frame = os.environ.get("FIRST_FRAME_URL", "").strip()
    last_frame = os.environ.get("LAST_FRAME_URL", "").strip()
    if not first_frame:
        raise SystemExit(
            "Set FIRST_FRAME_URL (and optionally LAST_FRAME_URL) to public HTTPS PNG/JPEG URLs "
            "(or upload local files via POST https://api.beatapi.io/v1/files)."
        )
    images = [first_frame] + ([last_frame] if last_frame else [])
    payload = {
        "model": DEFAULT_MODEL,
        "prompt": "Gentle dolly-in camera movement with natural wind and soft golden-hour light shift.",
        "images": images,
        "duration": 5,
        "resolution": "1080p",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    }
    task = create_task(payload)
    print("Submitted:", task["id"])
    print(json.dumps(wait_for_task(task["id"]), indent=2))
