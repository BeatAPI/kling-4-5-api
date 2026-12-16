import assert from 'node:assert/strict';
import test from 'node:test';
import { PRICING, estimateCost } from '../scripts/estimate-cost.mjs';

test('estimateCost matches verified BeatAPI Kling 4.5 Preview 8-second rates', () => {
  assert.ok(PRICING.length >= 5);

  const draft8s = estimateCost(0, 8);
  assert.equal(draft8s.id, 'kling-v4.5-preview-480p');
  assert.equal(draft8s.rateUsd, 0.049);
  assert.equal(draft8s.totalUsd, 0.392);
  assert.equal(draft8s.unit, 'second');

  const final8s = estimateCost(1, 8);
  assert.equal(final8s.id, 'kling-v4.5-preview-1080p');
  assert.equal(final8s.rateUsd, 0.1576);
  assert.equal(final8s.totalUsd, 1.2608);
});
