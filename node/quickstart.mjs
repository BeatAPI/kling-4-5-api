import crypto from 'node:crypto';

const BASE_URL = (process.env.BEATAPI_BASE_URL || 'https://api.beatapi.io').replace(/\/+$/, '');
const MODEL = process.env.BEATAPI_MODEL || 'kling-v4.5-preview';
const DRAFT_MODE = process.env.BEATAPI_DRAFT === 'true';
const API_KEY = process.env.BEATAPI_API_KEY;

if (!API_KEY) {
  console.error('Set BEATAPI_API_KEY from https://beatapi.io/dashboard/apikeys');
  process.exit(1);
}

const payload = {
  model: MODEL,
  prompt:
    'A tracking shot follows a red vintage tram through a rain-soaked city street at night, neon signs reflecting in puddles, cinematic shallow depth of field.',
  duration: 5,
  resolution: DRAFT_MODE ? '480p' : '1080p',
  aspect_ratio: '16:9',
  generate_audio: true,
  ...(DRAFT_MODE ? { draft: true } : {}),
};

const createRes = await fetch(`${BASE_URL}/v1/videos/tasks`, {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
    'Idempotency-Key': crypto.randomUUID(),
  },
  body: JSON.stringify(payload),
});
const created = await createRes.json();
if (!createRes.ok) throw new Error(JSON.stringify(created));

const taskId = created.data.id;
console.log('Created task:', taskId);

while (true) {
  const pollRes = await fetch(`${BASE_URL}/v1/tasks/${taskId}`, {
    headers: { Authorization: `Bearer ${API_KEY}` },
  });
  const polled = await pollRes.json();
  const task = polled.data;
  console.log('Status:', task.status);
  if (['succeeded', 'failed', 'canceled'].includes(task.status)) {
    console.log(JSON.stringify(task, null, 2));
    break;
  }
  await new Promise((r) => setTimeout(r, (task.poll_after_seconds || 8) * 1000));
}
