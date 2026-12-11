import type { DatabaseSync } from 'node:sqlite';
import type { RerankMode, SearchResponse } from '../api/model.ts';
import { rerank } from './reasoner.ts';
import { retrieve } from './retrieval.ts';

export async function search(database: DatabaseSync, query: string, mode: RerankMode, category?: string): Promise<SearchResponse> {
  const candidates = await retrieve(database, query, category);
  return { query, mode, results: await rerank(query, candidates, mode) };
}
