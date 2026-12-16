# Changelog

All notable changes to **BeatAPI/kling-4-5-api** are documented in this file.

## [2.0.0] - 2026-12-16

### Changed
- Upgraded repository and default model to live **Kling 4.5 Preview** (`kling-v4.5-preview`) on BeatAPI (`POST https://api.beatapi.io/v1/videos/tasks`).
- Added first-class support and client-side contract validation for **4–45s video generation**, **6 aspect ratios** (`16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`), **first & last frame (`images`)**, **synced stereo audio (`generate_audio`)**, **480p Draft Mode (`draft: true`)**, and **1080p draft promotion (`draft_task_id`)**.
- Updated `scripts/estimate-cost.mjs` to live verified BeatAPI pricing (`$0.049/sec` / `$0.392` per 8s 480p draft; `$0.1576/sec` / `$1.2608` per 8s 1080p final) alongside legacy `kling-v4` and `kling-v4-flash` rows.
- Renamed TypeScript client class to `BeatApiKling45Client` with `createDraft()` and `finalizeDraft()` helpers and added Python `create_draft()` / `finalize_draft()` helpers plus `examples/draft_to_final.py`.

## [1.0.0] - 2026-12-08

### Added
- Initial zero-dependency Python 3, Node.js 20+, TypeScript, and cURL starter kit with GitHub Actions CI.
