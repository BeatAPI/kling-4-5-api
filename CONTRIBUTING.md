# Contributing to BeatAPI/kling-4-5-api

Thank you for helping improve **BeatAPI/kling-4-5-api**!

## Development Guidelines

1. **Follow the live BeatAPI OpenAPI contract:** all generation routes target `https://api.beatapi.io/v1/videos/tasks` with `Authorization: Bearer <BEATAPI_API_KEY>` and `Idempotency-Key` headers on `POST` requests. See [Kling 4.5 Preview API Reference](https://docs.beatapi.io/api-reference/video-api/kling-v4-5-preview).
2. **Never commit secrets or real API keys:** use `.env` (gitignored) or environment variables for live testing.
3. **Keep zero runtime dependencies:** avoid adding heavy third-party HTTP libraries when stdlib `fetch` or `urllib.request` works cleanly.
4. **Run the full test suite before opening a PR:** every pull request runs `.github/workflows/ci.yml` automatically.

## Reporting Issues

Open an issue at [github.com/BeatAPI/kling-4-5-api/issues](https://github.com/BeatAPI/kling-4-5-api/issues) with:
- Your runtime version (Node.js / Python)
- Redacted request payload (never include your API key)
- The BeatAPI `task_id` or HTTP status code returned
