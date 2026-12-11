import type { DatabaseSync } from 'node:sqlite';
import { selectCandidates, type Document } from '../db/store.ts';
import { cosine, embedQuery } from './embedding.ts';

export interface Candidate {
  document: Document;
  similarity: number;
}

export async function retrieve(database: DatabaseSync, query: string, category?: string): Promise<Candidate[]> {
  // Layer 1 selects candidates using SQLite metadata. Layer 2 ranks their stored vectors.
  const documents = selectCandidates(database, category);
  if (!documents.length) return [];
  const queryVector = await embedQuery(query);
  return documents
    .map((document) => ({ document, similarity: cosine(queryVector, document.embedding) }))
    .sort((a, b) => b.similarity - a.similarity)
    .slice(0, 10);
}
