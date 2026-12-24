<p align="center">
  <a href="https://beatapi.io/kling-4.5-api">
    <img src="assets/banner.svg" alt="Kling 4.5 Preview API Starter Kit by BeatAPI" width="100%" />
  </a>
</p>

# Kling 4.5 Preview API — Python, Node.js, TypeScript & cURL Client (by BeatAPI)

[![CI](https://github.com/BeatAPI/kling-4-5-api/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/kling-4-5-api/actions/workflows/ci.yml)
[![Powered by BeatAPI](https://img.shields.io/badge/Powered%20by-BeatAPI-1258ff?style=flat-square)](https://beatapi.io/kling-4.5-api)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-22c55e?style=flat-square)](https://github.com/BeatAPI/kling-4-5-api)
[![Try on RapidAPI](https://img.shields.io/badge/Try%20on-RapidAPI-0055DA?style=flat-square)](https://rapidapi.com/kh844257437/api/kling-4-5-4-0-api-cinematic-ai-video-generator-1080p)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

**[Kling 4.5 Preview API Page](https://beatapi.io/kling-4.5-api) ([中文](https://beatapi.io/zh/kling-4.5-api) · [日本語](https://beatapi.io/ja/kling-4.5-api)) · [Prompt Gallery](https://beatapi.io/kling-4-5-prompts) ([中文](https://beatapi.io/zh/kling-4-5-prompts)) · [Awesome Prompts](https://github.com/BeatAPI/awesome-kling-4-5-prompts) · [API Reference](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview) · [What Is Kling 4.5 Preview?](https://beatapi.io/blog/what-is-kling-4-5-preview) · [MCP Server](https://github.com/BeatAPI/kling-4-5-mcp) · [ComfyUI Nodes](https://github.com/BeatAPI/kling-4-5-comfyui) · [n8n Node](https://github.com/BeatAPI/n8n-nodes-kling-4-5)**

Zero-dependency **Python 3**, **Node.js 20+**, **TypeScript**, and **cURL** starter kit plus a local USD cost estimator for calling **Kling 4.5 Preview** (`kling-v4.5-preview`) live through BeatAPI's unified REST gateway (`POST https://api.beatapi.io/v1/videos/tasks`).

- **Live Model:** `kling-v4.5-preview` — **4 to 45 second 1080p videos** with synced stereo audio (`generate_audio: true` by default), from text, a first frame, or a first + last frame pair
- **Two-Stage 480p Draft Mode:** Preview takes first at **$0.049/sec** (`$0.392` per 8s clip) with `draft: true`, then promote only the keepers to 1080p within 7 days via `draft_task_id` at **$0.1576/sec** (`$1.2608` per 8s clip)
- **Legacy Compatibility:** Switch `BEATAPI_MODEL` to `kling-v4` or `kling-v4-flash` on the same gateway endpoint whenever you need Kling v4 multimodal references
- **Get a BeatAPI API Key:** [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys)

## Architecture

```mermaid
flowchart LR
  A["Python / Node.js / TypeScript / cURL App"] --> B["BeatAPI Kling 4.5 Client"]
  B -->|"Optional local frames"| C["POST /v1/files"]
  C -->|"Public HTTPS URL"| B
  B -->|"model=kling-v4.5-preview + Idempotency-Key"| D["POST /v1/videos/tasks"]
  D -->|"480p draft: true or 1080p final"| E["Poll GET /v1/tasks/{id} or callback_url"]
  E -->|"succeeded (draft)"| F["Promote via draft_task_id → 1080p"]
  E -->|"succeeded (1080p)"| G["MP4 Video URL + Usage Receipt"]
  E -->|"failed / moderated"| H["100% Automatic Refund"]
```

## Included Files & Examples

- [`python/client.py`](python/client.py) — Zero-dependency Python 3 client (`create_task`, `create_draft`, `finalize_draft`, `wait_for_task`, `validate_kling_45_payload`).
- [`examples/text_to_video.py`](examples/text_to_video.py) — Direct 1080p text-to-video generation with synced stereo audio.
- [`examples/image_to_video.py`](examples/image_to_video.py) — First-frame or first + last frame video generation (`images`).
- [`examples/draft_to_final.py`](examples/draft_to_final.py) — Two-stage **480p Draft (`draft: true`) → 1080p Final (`draft_task_id`)** workflow.
- [`examples/reference_to_video.py`](examples/reference_to_video.py) — Legacy `kling-v4` multimodal reference example.
- [`node/quickstart.mjs`](node/quickstart.mjs) & [`node/poll.mjs`](node/poll.mjs) — Zero-dependency Node.js 20+ ESM scripts (supports `BEATAPI_DRAFT=true`).
- [`typescript/client.ts`](typescript/client.ts) — Strictly typed zero-dependency TypeScript client (`BeatApiKling45Client`) for Next.js, Express, Bun, Deno, and Workers.
- [`examples/webhook_handler.mjs`](examples/webhook_handler.mjs) — Production webhook receiver for `callback_url` async delivery.
- [`curl/examples.sh`](curl/examples.sh) — Direct REST cURL commands for 1080p, 480p Draft, `draft_task_id` finalization, and polling.
- [`scripts/estimate-cost.mjs`](scripts/estimate-cost.mjs) — Offline USD cost estimator verified against `GET /v1/pricing`.

## Verified Live BeatAPI Pricing

Billed per output second. Synced stereo audio (`generate_audio`), aspect ratio, and frame inputs do not change the rate. Failed or moderated tasks are **100% automatically refunded**. See [beatapi.io/pricing](https://beatapi.io/pricing).

| Model / Spec | Resolution | Per Second | 8s Clip | Notes |
| --- | --- | ---: | ---: | --- |
| `kling-v4.5-preview` (`kling-v4.5-preview-480p`) | `480p` (`draft: true`) | **$0.049** / s | **$0.392** | Fast Draft Mode; promote to 1080p within 7 days via `draft_task_id` |
| `kling-v4.5-preview` (`kling-v4.5-preview-1080p`) | `1080p` | **$0.1576** / s | **$1.2608** | 4–45s final render with synced stereo audio |
| `kling-v4-flash` (legacy) | `720p` | **$0.0799** / s | **$0.6392** | Legacy fast v4 tier |
| `kling-v4` (legacy) | `720p` / `1080p` | **$0.15** / **$0.23** / s | **$1.20** / **$1.84** | Legacy v4 with multimodal reference inputs |

> Note: A draft and the 1080p final promoted from it are two separate tasks, each billed at its own resolution rate.

## Quick Start

```bash
git clone https://github.com/BeatAPI/kling-4-5-api.git
cd kling-4-5-api
cp .env.example .env
export BEATAPI_API_KEY=sk-your-beatapi-key

# 1. Estimate exact USD cost locally (zero API key needed)
node scripts/estimate-cost.mjs 8

# 2. Run zero-dependency Node.js 20+ example (add BEATAPI_DRAFT=true for 480p draft)
node node/quickstart.mjs

# 3. Or run zero-dependency Python 3 examples
python3 examples/text_to_video.py
python3 examples/draft_to_final.py
```

## Inline Examples

### Python 3 — 480p Draft to 1080p Final (Zero Dependencies)

```python
from python.client import create_draft, finalize_draft, wait_for_task

# 1. Preview at 480p ($0.049/sec)
draft = create_draft(
    prompt="Waves crash against a basalt cliff at dusk, white spray in warm golden light, the camera slowly pushes in.",
    duration=8,
    aspect_ratio="16:9",
    generate_audio=True,
)
draft_done = wait_for_task(draft["id"])
print("Draft 480p:", draft_done["output"]["url"])

# 2. Render keeper at 1080p within 7 days ($0.1576/sec)
final_task = finalize_draft(draft_done["id"])
final_done = wait_for_task(final_task["id"])
print("Final 1080p:", final_done["output"]["url"])
```

### TypeScript (`BeatApiKling45Client`)

```ts
import { BeatApiKling45Client } from './typescript/client';

const client = new BeatApiKling45Client(); // reads BEATAPI_API_KEY

const task = await client.createTask({
  prompt: 'A tracking shot follows a red vintage tram through a rain-soaked city street at night.',
  duration: 10,
  aspect_ratio: '16:9',
  resolution: '1080p',
  generate_audio: true,
});

const result = await client.waitForTask(task.id);
console.log(result.output?.url);
```

### cURL (Create & Poll)

```bash
# Submit 1080p task
curl -sS -X POST "https://api.beatapi.io/v1/videos/tasks" \
  -H "Authorization: Bearer $BEATAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "model": "kling-v4.5-preview",
    "prompt": "Waves crash against a basalt cliff at dusk, white spray in warm golden light, the camera slowly pushes in.",
    "duration": 5,
    "aspect_ratio": "16:9",
    "resolution": "1080p",
    "generate_audio": true
  }'

# Poll result
curl -sS "https://api.beatapi.io/v1/tasks/TASK_ID" \
  -H "Authorization: Bearer $BEATAPI_API_KEY"
```

## Kling 4.5 Preview Request Contract

Official OpenAPI reference: [docs.beatapi.io/api-reference/video-api/kling-v4-5-preview](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview)

| Parameter | Type | Allowed Values / Range | Notes |
| --- | --- | --- | --- |
| `model` | `string` (required) | `kling-v4.5-preview` | Legacy options on the same endpoint: `kling-v4`, `kling-v4-flash`. |
| `prompt` | `string` | 1–5,000 characters | Required unless `draft_task_id` is sent; forbidden with `draft_task_id`. |
| `duration` | `integer` | `4`–`45` (default `5`) | Whole output seconds. Forbidden with `draft_task_id`. |
| `aspect_ratio` | `string` | `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9` | Default `16:9` (no `auto`/`adaptive`). Forbidden with `draft_task_id`. |
| `resolution` | `string` | `480p`, `1080p` (default `1080p`) | `480p` is valid **only** with `draft: true`; finals are always `1080p`. |
| `images` | `string[]` | 1–2 public `https://` URLs | 1 image = first frame; 2 images = `[first_frame, last_frame]`. No reference inputs on 4.5 Preview. |
| `draft` | `boolean` | `true` / `false` (default `false`) | Creates a 480p trial task. Cannot be combined with `draft_task_id`. |
| `draft_task_id` | `string` | `^task_[0-9A-Za-z]{32}$` | Promotes a succeeded 480p draft (≤7 days old, once) to a 1080p final. Send only `model`, `draft_task_id`, and optionally `resolution: "1080p"` / `callback_url`. |
| `generate_audio` | `boolean` | `true` / `false` (default `true`) | Synced stereo soundtrack at no extra cost. Forbidden with `draft_task_id`. |
| `callback_url` | `string` | Public `https://` URL (≤2048 chars) | Signed webhook callback (`x-beatapi-signature`). |

## Production Workflow Recipes

### 1. Budget-Safe Multi-Shot Iteration (480p Draft → 1080p Final)
Iterate 3–4 camera/pacing takes at 480p (`$0.049/sec`), then promote only the winning take to 1080p (`$0.1576/sec`) via `draft_task_id`. A 4-take exploration of a 10s shot costs `4 × $0.49 + $1.576 = $3.536` instead of `4 × $1.576 = $6.304` (~44% savings).

### 2. Long-Form Single-Take Storytelling (Up to 45 Seconds)
Kling 4.5 Preview extends single-task duration up to **45 seconds** with synchronized stereo audio—describe beat transitions chronologically in `prompt` (up to 5,000 chars) with lighting, camera moves, and ambient/foley sound cues.

### 3. Controlled Start-to-End Transitions (`images[0]` → `images[1]`)
Pass 2 HTTPS URLs in `images` (upload local assets via `POST /v1/files` first) to anchor both the opening composition and closing hero frame cleanly.

## Troubleshooting & HTTP Status Codes

| HTTP Status | Meaning | How to Fix |
| --- | --- | --- |
| `400 Bad Request` | Contract violation (e.g., `480p` without `draft: true`, or `prompt` with `draft_task_id`) | Follow the parameter rules above; `error.message` names the exact field. |
| `401 Unauthorized` | Missing or invalid `BEATAPI_API_KEY` | Generate or rotate your key at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys). |
| `402 Payment Required` | Insufficient USD balance | Top up your BeatAPI balance; failed jobs are refunded automatically. |
| `409 Conflict` | `Idempotency-Key` reused with a different request body | Use a fresh UUID per distinct payload. |
| `429 Too Many Requests` | Short-term burst rate limit hit | Respect `Retry-After` and reuse the same `Idempotency-Key`. |
| `status: "failed"` | Upstream render or moderation failure | Inspect `task.error_code` and `task.error_message`; 100% automatically refunded. |

## Running Tests

```bash
python3 -m py_compile python/__init__.py python/client.py examples/*.py tests/test_client.py
python3 -m unittest discover -s tests -v
node --check node/quickstart.mjs node/poll.mjs scripts/estimate-cost.mjs examples/webhook_handler.mjs
node --test tests/test_estimator.mjs
bash -n curl/examples.sh
```

## Related BeatAPI Projects & Resources

- **Kling 4.5 Preview Product Page & Playground:** [beatapi.io/kling-4.5-api](https://beatapi.io/kling-4.5-api) · [中文](https://beatapi.io/zh/kling-4.5-api) · [日本語](https://beatapi.io/ja/kling-4.5-api)
- **Kling 4.5 Prompt Gallery:** [beatapi.io/kling-4-5-prompts](https://beatapi.io/kling-4-5-prompts) · [中文画廊](https://beatapi.io/zh/kling-4-5-prompts)
- **Awesome Kling 4.5 Prompts (GitHub):** [BeatAPI/awesome-kling-4-5-prompts](https://github.com/BeatAPI/awesome-kling-4-5-prompts)
- **What Is Kling 4.5 Preview? (Deep Dive):** [beatapi.io/blog/what-is-kling-4-5-preview](https://beatapi.io/blog/what-is-kling-4-5-preview)
- **API Documentation:** [docs.beatapi.io/api-reference/video-api/kling-v4-5-preview](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview) · [docs.beatapi.io](https://beatapi.io/docs)
- **Live Pricing:** [beatapi.io/pricing](https://beatapi.io/pricing) · **Legacy Kling V4:** [beatapi.io/kling-v4-api](https://beatapi.io/kling-v4-api)
- **MCP Server (Claude / Cursor / Glama):** [BeatAPI/kling-4-5-mcp](https://github.com/BeatAPI/kling-4-5-mcp)
- **ComfyUI Custom Nodes:** [BeatAPI/kling-4-5-comfyui](https://github.com/BeatAPI/kling-4-5-comfyui)
- **n8n Community Node:** [BeatAPI/n8n-nodes-kling-4-5](https://github.com/BeatAPI/n8n-nodes-kling-4-5)

## Also Available On

[![Try on RapidAPI](https://img.shields.io/badge/Try%20on-RapidAPI-0055DA?style=flat-square)](https://rapidapi.com/kh844257437/api/kling-4-5-4-0-api-cinematic-ai-video-generator-1080p)

- **RapidAPI Hub:** [Kling 4.5 API on RapidAPI](https://rapidapi.com/kh844257437/api/kling-4-5-4-0-api-cinematic-ai-video-generator-1080p) — official BeatAPI access channel on RapidAPI Hub

## License

MIT — see [LICENSE](LICENSE).
