/**
 * Zero-key BeatAPI cost estimator for Kling 4.5 Preview (plus legacy Kling v4 tiers).
 * Verified against GET https://api.beatapi.io/v1/pricing (2026-12-16).
 */
export const PRICING = [
  {
    id: 'kling-v4.5-preview-480p',
    model: 'kling-v4.5-preview',
    tier: '480p Draft (kling-v4.5-preview)',
    rate: 0.049,
    note: '$0.392 per 8s draft · synced stereo audio included · promotable to 1080p within 7 days',
  },
  {
    id: 'kling-v4.5-preview-1080p',
    model: 'kling-v4.5-preview',
    tier: '1080p Final (kling-v4.5-preview)',
    rate: 0.1576,
    note: '$1.2608 per 8s final · 4–45s · synced stereo audio included',
  },
  {
    id: 'kling-v4-flash-720p',
    model: 'kling-v4-flash',
    tier: '720p (kling-v4-flash legacy)',
    rate: 0.0799,
    note: '$0.6392 per 8s clip (fast v4 tier)',
  },
  {
    id: 'kling-v4-720p',
    model: 'kling-v4',
    tier: '720p (kling-v4 legacy)',
    rate: 0.15,
    note: '$1.20 per 8s clip (supports multimodal references)',
  },
  {
    id: 'kling-v4-1080p',
    model: 'kling-v4',
    tier: '1080p (kling-v4 legacy)',
    rate: 0.23,
    note: '$1.84 per 8s clip (supports multimodal references)',
  },
];

export function estimateCost(tierIndex = 1, units = 8) {
  const row = PRICING[tierIndex] ?? PRICING[0];
  return {
    id: row.id,
    model: row.model,
    tier: row.tier,
    unit: 'second',
    units,
    rateUsd: row.rate,
    totalUsd: Number((row.rate * units).toFixed(4)),
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const units = Number(process.argv[2] || 8);
  console.table(PRICING.map((_, i) => estimateCost(i, units)));
}
