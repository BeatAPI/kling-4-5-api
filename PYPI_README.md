# beatapi-kling-4-5

Python client for the [Kling 4.5 API](https://beatapi.io/kling-4.5-api) on BeatAPI. Submit video generation jobs and fetch outputs from Python using your `BEATAPI_API_KEY`.

Review supported fields and response shapes in the [Kling 4.5 API Documentation](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview), explore sample prompts in the [Kling 4.5 Prompt Gallery](https://beatapi.io/kling-4-5-prompts), and confirm pay-as-you-go rates on [BeatAPI Pricing](https://beatapi.io/pricing).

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

## Resources

- **Model Page**: [Kling 4.5 API](https://beatapi.io/kling-4.5-api)
- **Pricing**: [BeatAPI Pricing](https://beatapi.io/pricing)
- **API Reference**: [Kling 4.5 API Documentation](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview)
- **Prompt Examples**: [Kling 4.5 Prompt Gallery](https://beatapi.io/kling-4-5-prompts)
- **Repository**: [BeatAPI/kling-4-5-api on GitHub](https://github.com/BeatAPI/kling-4-5-api)
- **Issues**: [BeatAPI/kling-4-5-api issues](https://github.com/BeatAPI/kling-4-5-api/issues)
