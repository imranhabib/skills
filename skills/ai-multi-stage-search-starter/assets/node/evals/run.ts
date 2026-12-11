import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { parse } from 'yaml';
import { ingest } from '../backend/src/ingest/ingest.ts';
import { createApp } from '../backend/src/main.ts';
import { judge, type EvalCase } from './judge.ts';

const { cases } = parse(readFileSync(new URL('./traces.yaml', import.meta.url), 'utf8')) as { cases: EvalCase[] };
assert.ok(cases.length > 0, 'Add at least one case to evals/traces.yaml.');

const directory = mkdtempSync(join(tmpdir(), 'ai-search-eval-'));
const databasePath = join(directory, 'eval.sqlite3');
try {
  await ingest(databasePath);
  const app = createApp({ databasePath, mode: 'demo' });
  try {
    for (const test of cases) {
      const response = await app.inject({ method: 'GET', url: '/api/search', query: { q: test.query } });
      assert.equal(response.statusCode, 200, response.body);
      judge(test, response.json());
      console.log(`PASS ${test.query} → ${test.expected_id}`);
    }
  } finally {
    await app.close();
  }
} finally {
  rmSync(directory, { recursive: true, force: true });
}
