"""Zero-dependency Python 3 client for Kling 4.5 Preview via BeatAPI."""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
import uuid
from typing import Any, Dict, Sequence

BASE_URL = os.environ.get("BEATAPI_BASE_URL", "https://api.beatapi.io").rstrip("/")
DEFAULT_MODEL = os.environ.get("BEATAPI_MODEL", "kling-v4.5-preview")
ENDPOINT = "/v1/videos/tasks"

KLING_45_MODEL = "kling-v4.5-preview"
KLING_45_ASPECT_RATIOS = ("16:9", "9:16", "1:1", "4:3", "3:4", "21:9")
KLING_45_RESOLUTIONS = ("480p", "1080p")
TASK_ID_RE = re.compile(r"^task_[0-9A-Za-z]{32}$")
DRAFT_FORBIDDEN_FIELDS = ("prompt", "images", "duration", "aspect_ratio", "generate_audio", "draft")


def _headers(api_key: str, idempotency: bool = False, idempotency_key: str | None = None) -> Dict[str, str]:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "beatapi-kling-4-5-python/2.0.0",
    }
    if idempotency:
        headers["Idempotency-Key"] = idempotency_key or str(uuid.uuid4())
    return headers


def validate_kling_45_payload(payload: Dict[str, Any]) -> None:
    """Validate Kling 4.5 Preview request rules before calling the gateway."""
    model = payload.get("model", DEFAULT_MODEL)
    if model != KLING_45_MODEL:
        return

    draft = bool(payload.get("draft"))
    draft_task_id = payload.get("draft_task_id")

    if draft and draft_task_id:
        raise ValueError("Send either draft=True or draft_task_id, not both.")

    if draft_task_id is not None:
        if not isinstance(draft_task_id, str) or not TASK_ID_RE.match(draft_task_id):
            raise ValueError('draft_task_id must match "task_" followed by 32 alphanumeric characters.')
        for field in DRAFT_FORBIDDEN_FIELDS:
            if payload.get(field) is not None and payload.get(field) is not False:
                raise ValueError(
                    f"{field} cannot be sent with draft_task_id: the 1080p final inherits all draft settings."
                )
        resolution = payload.get("resolution")
        if resolution is not None and resolution != "1080p":
            raise ValueError('A final video from draft_task_id is 1080p only; omit resolution or pass "1080p".')
        return

    prompt = payload.get("prompt")
    if not isinstance(prompt, str) or not (1 <= len(prompt) <= 5000):
        raise ValueError("prompt is required (1–5000 characters) unless draft_task_id is set.")

    resolution = payload.get("resolution")
    if resolution is not None and resolution not in KLING_45_RESOLUTIONS:
        raise ValueError(f"resolution must be one of {KLING_45_RESOLUTIONS}.")
    if draft and resolution is not None and resolution != "480p":
        raise ValueError('A draft is 480p only; omit resolution or send "480p".')
    if not draft and resolution == "480p":
        raise ValueError('Kling 4.5 Preview renders 1080p; 480p is only for drafts (send draft=True).')

    duration = payload.get("duration")
    if duration is not None:
        if isinstance(duration, bool) or not isinstance(duration, int) or not (4 <= duration <= 45):
            raise ValueError("duration must be an integer between 4 and 45 seconds.")

    aspect_ratio = payload.get("aspect_ratio")
    if aspect_ratio is not None and aspect_ratio not in KLING_45_ASPECT_RATIOS:
        raise ValueError(f"aspect_ratio must be one of {KLING_45_ASPECT_RATIOS}.")

    images = payload.get("images")
    if images is not None:
        if not isinstance(images, (list, tuple)) or not (1 <= len(images) <= 2):
            raise ValueError("images must contain 1 (first frame) or 2 (first and last frame) HTTPS URLs.")
        for url in images:
            if not isinstance(url, str) or not url.startswith("https://"):
                raise ValueError("Every item in images must be a public https:// URL.")


def create_task(
    payload: Dict[str, Any],
    api_key: str | None = None,
    *,
    idempotency_key: str | None = None,
) -> Dict[str, Any]:
    key = (api_key or os.environ.get("BEATAPI_API_KEY", "")).strip()
    if not key:
        raise RuntimeError("Set BEATAPI_API_KEY from https://beatapi.io/dashboard/apikeys")
    body = {"model": DEFAULT_MODEL, **payload}
    validate_kling_45_payload(body)
    req = urllib.request.Request(
        f"{BASE_URL}{ENDPOINT}",
        data=json.dumps(body).encode("utf-8"),
        headers=_headers(key, idempotency=True, idempotency_key=idempotency_key),
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))["data"]


def create_draft(
    prompt: str,
    *,
    duration: int = 5,
    aspect_ratio: str = "16:9",
    images: Sequence[str] | None = None,
    generate_audio: bool = True,
    callback_url: str | None = None,
    api_key: str | None = None,
) -> Dict[str, Any]:
    """Create a cheaper 480p Kling 4.5 Preview draft ($0.049/sec)."""
    payload: Dict[str, Any] = {
        "model": KLING_45_MODEL,
        "prompt": prompt,
        "duration": duration,
        "aspect_ratio": aspect_ratio,
        "resolution": "480p",
        "draft": True,
        "generate_audio": generate_audio,
    }
    if images:
        payload["images"] = list(images)
    if callback_url:
        payload["callback_url"] = callback_url
    return create_task(payload, api_key=api_key)


def finalize_draft(
    draft_task_id: str,
    *,
    callback_url: str | None = None,
    api_key: str | None = None,
) -> Dict[str, Any]:
    """Render a 1080p final ($0.1576/sec) from a succeeded 480p draft within 7 days."""
    payload: Dict[str, Any] = {
        "model": KLING_45_MODEL,
        "draft_task_id": draft_task_id,
        "resolution": "1080p",
    }
    if callback_url:
        payload["callback_url"] = callback_url
    return create_task(payload, api_key=api_key)


def wait_for_task(task_id: str, api_key: str | None = None, timeout: int = 900) -> Dict[str, Any]:
    key = (api_key or os.environ.get("BEATAPI_API_KEY", "")).strip()
    if not key:
        raise RuntimeError("Set BEATAPI_API_KEY from https://beatapi.io/dashboard/apikeys")
    deadline = time.time() + timeout
    while True:
        req = urllib.request.Request(f"{BASE_URL}/v1/tasks/{task_id}", headers=_headers(key), method="GET")
        with urllib.request.urlopen(req, timeout=30) as resp:
            task = json.loads(resp.read().decode("utf-8"))["data"]
        if task.get("status") in ("succeeded", "failed", "canceled"):
            return task
        if time.time() >= deadline:
            raise TimeoutError(f"Task {task_id} still {task.get('status')} after {timeout}s")
        time.sleep(max(4, min(15, int(task.get("poll_after_seconds") or 8))))


if __name__ == "__main__":
    sample: Dict[str, Any] = {
        "model": DEFAULT_MODEL,
        "prompt": "Waves crash against a basalt cliff at dusk, white spray in warm golden light, the camera slowly pushes in.",
        "duration": 5,
        "resolution": "1080p",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    }
    created = create_task(sample)
    print("Submitted task:", created["id"])
    result = wait_for_task(created["id"])
    print(json.dumps(result, indent=2))
