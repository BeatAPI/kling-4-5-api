"""Text-to-video example for Kling 4.5 Preview via BeatAPI."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from client import DEFAULT_MODEL, create_task, wait_for_task

if __name__ == "__main__":
    task = create_task({
        "model": DEFAULT_MODEL,
        "prompt": "Waves crash against a basalt cliff at dusk, white spray in warm golden light, the camera slowly pushes in, natural ocean surf audio.",
        "duration": 5,
        "resolution": "1080p",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    })
    print("Submitted:", task["id"])
    print(json.dumps(wait_for_task(task["id"]), indent=2))
