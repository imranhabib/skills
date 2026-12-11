import assert from 'node:assert/strict';
import type { SearchResponse } from '../backend/src/api/model.ts';

export interface EvalCase {
  query: string;
  expected_id: string;
  expected_source_url: string;
}

export function judge(test: EvalCase, response: SearchResponse): void {
  assert.equal(response.query, test.query);
  assert.equal(response.mode, 'demo');
  assert.equal(response.results.length, 2);
  const [top] = response.results;
  assert.equal(top.id, test.expected_id, 'wrong top result');
  assert.equal(top.source_url, test.expected_source_url, 'wrong source URL');
  assert.ok(top.explanation.trim(), 'missing explanation');
}
