"""Two-stage 480p Draft -> 1080p Final workflow for Kling 4.5 Preview via BeatAPI."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from client import create_draft, finalize_draft, wait_for_task

if __name__ == "__main__":
    # Stage 1: Generate a cheaper 480p draft ($0.049/sec; $0.392 per 8s clip)
    draft = create_draft(
        prompt="A tracking shot follows a red vintage tram through a rain-soaked city street at night, neon reflections on wet tracks, rain and tram bell audio.",
        duration=8,
        aspect_ratio="16:9",
        generate_audio=True,
    )
    print("Draft submitted:", draft["id"])
    draft_result = wait_for_task(draft["id"])
    if draft_result.get("status") != "succeeded":
        raise SystemExit(f"Draft failed (auto-refunded): {draft_result.get('error_message')}")
    print("Draft 480p URL:", (draft_result.get("output") or {}).get("url"))

    # Stage 2: Promote the keeper draft to 1080p final within 7 days ($0.1576/sec; $1.2608 per 8s clip)
    final_task = finalize_draft(draft_result["id"])
    print("Final 1080p submitted:", final_task["id"])
    final_result = wait_for_task(final_task["id"])
    print(json.dumps(final_result, indent=2))
