# Kling 4.5 API Python Client

Kling 4.5 is Kuaishou's video generation model for 4–45 second clips with synchronized stereo audio and first- and last-frame control.

The Python client and CLI submit video tasks and poll for results using `BEATAPI_API_KEY`.

[Kling 4.5 API](https://beatapi.io/kling-4.5-api) · [Kling 4.5 video examples and prompts](https://beatapi.io/kling-4-5-prompts) · [API pricing](https://beatapi.io/pricing) · [Kling 4.5 API reference](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview)

## Installation

```bash
python -m pip install beatapi-kling-4-5
export BEATAPI_API_KEY="your-api-key"
```

## Python

```python
from beatapi_kling_4_5 import create_task, wait_for_task

task = create_task({
    "model": "kling-v4.5-preview",
    "prompt": "Waves crash against a basalt cliff at dusk.",
    "duration": 5,
    "resolution": "1080p",
    "aspect_ratio": "16:9",
    "generate_audio": True
})
print(task["id"])
print(wait_for_task(task["id"]))
```

## CLI

Omit `--wait` to return the submitted task immediately.

```bash
beatapi-kling-4-5 --wait '{"prompt":"Waves crash against a basalt cliff at dusk.","duration":5,"resolution":"1080p","aspect_ratio":"16:9","generate_audio":true}'
```

## Pricing snapshot

480p drafts cost $0.049/s and 1080p renders $0.1576/s.

[Report a client issue](https://github.com/BeatAPI/kling-4-5-api/issues)

## Companion repositories

| Repository | Use case |
| --- | --- |
| [kling-4-5-api](https://github.com/BeatAPI/kling-4-5-api) | Python client and API examples |
| [kling-4-5-mcp](https://github.com/BeatAPI/kling-4-5-mcp) | MCP tools for AI assistants |
| [n8n-nodes-kling-4-5](https://github.com/BeatAPI/n8n-nodes-kling-4-5) | n8n workflow automation |
| [kling-4-5-comfyui](https://github.com/BeatAPI/kling-4-5-comfyui) | ComfyUI nodes and workflows |
| [awesome-kling-4-5-prompts](https://github.com/BeatAPI/awesome-kling-4-5-prompts) | Prompts and credited video examples |
