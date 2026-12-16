#!/usr/bin/env bash
set -euo pipefail

: "${BEATAPI_API_KEY:?Set BEATAPI_API_KEY from https://beatapi.io/dashboard/apikeys}"
MODEL="${BEATAPI_MODEL:-kling-v4.5-preview}"

# 1. Create a 1080p Kling 4.5 Preview generation task ($0.1576/sec)
curl -sS -X POST "https://api.beatapi.io/v1/videos/tasks" \
  -H "Authorization: Bearer ${BEATAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "model": "'"${MODEL}"'",
    "prompt": "Waves crash against a basalt cliff at dusk, white spray in warm golden light, the camera slowly pushes in.",
    "duration": 5,
    "resolution": "1080p",
    "aspect_ratio": "16:9",
    "generate_audio": true
  }'

# 2. Create a cheaper 480p Draft Mode task ($0.049/sec; $0.392 per 8s clip)
# curl -sS -X POST "https://api.beatapi.io/v1/videos/tasks" \
#   -H "Authorization: Bearer ${BEATAPI_API_KEY}" \
#   -H "Content-Type: application/json" \
#   -H "Idempotency-Key: $(uuidgen)" \
#   -d '{
#     "model": "kling-v4.5-preview",
#     "prompt": "Waves crash against a basalt cliff at dusk, white spray in warm golden light.",
#     "duration": 8,
#     "aspect_ratio": "16:9",
#     "draft": true,
#     "resolution": "480p",
#     "generate_audio": true
#   }'

# 3. Promote a succeeded 480p draft to a 1080p final within 7 days (send only model + draft_task_id + optional resolution)
# curl -sS -X POST "https://api.beatapi.io/v1/videos/tasks" \
#   -H "Authorization: Bearer ${BEATAPI_API_KEY}" \
#   -H "Content-Type: application/json" \
#   -H "Idempotency-Key: $(uuidgen)" \
#   -d '{
#     "model": "kling-v4.5-preview",
#     "draft_task_id": "task_7Qm2Xc9LpR4vT8sKa1Nf6YbH3eWdJ0uZ",
#     "resolution": "1080p"
#   }'

# 4. Poll result (replace TASK_ID)
# curl -sS "https://api.beatapi.io/v1/tasks/TASK_ID" -H "Authorization: Bearer ${BEATAPI_API_KEY}"
