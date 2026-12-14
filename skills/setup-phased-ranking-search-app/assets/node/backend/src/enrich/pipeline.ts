import type { SourceRecord } from '../adapters/base.ts';

export interface EnrichedRecord extends SourceRecord {
  summary: string;
}

export function enrich(record: SourceRecord): EnrichedRecord {
  const text = record.text.trim().replace(/\s+/g, ' ');
  const source = new URL(record.source_url);
  if (!['https:', 'http:'].includes(source.protocol)) {
    throw new Error(`Record ${record.id} needs an HTTP or HTTPS source URL.`);
  }
  const tags = [...new Set(record.tags.map((tag) => tag.trim().toLowerCase()).filter(Boolean))];
  return { ...record, text, tags, summary: text.match(/^.*?[.!?](?=\s|$)/)?.[0] ?? text };
}
