import type { DatabaseSync } from 'node:sqlite';
import type { FastifyInstance } from 'fastify';
import { search } from '../retrieval/coordinator.ts';
import type { RerankMode, SearchQuery } from './model.ts';

export function searchRoutes(app: FastifyInstance, database: DatabaseSync, mode: RerankMode): void {
  app.get<{ Querystring: SearchQuery }>('/api/search', {
    schema: {
      querystring: {
        type: 'object',
        properties: { q: { type: 'string', minLength: 1, maxLength: 500 }, category: { type: 'string' } },
        required: ['q'],
      },
    },
  }, async ({ query }, reply) => {
    const text = query.q.trim();
    if (!text) return reply.code(400).send({ error: 'Enter a search query.' });
    return search(database, text, mode, query.category);
  });
}
