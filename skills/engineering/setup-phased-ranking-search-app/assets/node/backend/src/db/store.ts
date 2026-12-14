import type { DatabaseSync } from 'node:sqlite';
import type { EnrichedRecord } from '../enrich/pipeline.ts';

export interface Document extends EnrichedRecord {
  embedding: number[];
}

type StoredDocument = Omit<Document, 'tags' | 'embedding'> & { tags: string; embedding: string };

export function upsertDocuments(database: DatabaseSync, documents: Document[]): void {
  const upsert = database.prepare(`
    INSERT INTO documents (id, title, category, text, summary, source_url, tags, embedding)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ON CONFLICT(id) DO UPDATE SET title=excluded.title, category=excluded.category,
      text=excluded.text, summary=excluded.summary, source_url=excluded.source_url,
      tags=excluded.tags, embedding=excluded.embedding
  `);
  database.exec('BEGIN');
  try {
    for (const document of documents) {
      upsert.run(document.id, document.title, document.category, document.text,
        document.summary, document.source_url, JSON.stringify(document.tags),
        JSON.stringify(document.embedding));
    }
    database.exec('COMMIT');
  } catch (error) {
    database.exec('ROLLBACK');
    throw error;
  }
}

export function selectCandidates(database: DatabaseSync, category?: string): Document[] {
  const rows = database.prepare(`
    SELECT id, title, category, text, summary, source_url, tags, embedding FROM documents
    WHERE (? IS NULL OR category = ?) ORDER BY id LIMIT 50
  `).all(category ?? null, category ?? null) as StoredDocument[];
  return rows.map((row) => ({ ...row, tags: JSON.parse(row.tags), embedding: JSON.parse(row.embedding) }));
}
