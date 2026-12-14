import { readFileSync } from 'node:fs';
import { parse } from 'yaml';
import type { SourceAdapter, SourceRecord } from '../base.ts';

const fields = ['id', 'title', 'category', 'text', 'source_url'] as const;

function isSourceRecord(value: unknown): value is SourceRecord {
  if (!value || typeof value !== 'object') return false;
  const record = value as Record<string, unknown>;
  return fields.every((field) => typeof record[field] === 'string' && record[field].trim())
    && Array.isArray(record.tags)
    && record.tags.every((tag) => typeof tag === 'string');
}

export const seedAdapter: SourceAdapter = {
  load() {
    const file = new URL('../../../data/seed.yaml', import.meta.url);
    const data = parse(readFileSync(file, 'utf8'));
    if (!Array.isArray(data?.records) || !data.records.every(isSourceRecord)) {
      throw new Error('Expected a records list with id, title, category, text, source_url, and tags.');
    }
    return data.records;
  },
};
