import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import staticFiles from '@fastify/static';
import Fastify from 'fastify';
import type { RerankMode } from './api/model.ts';
import { searchRoutes } from './api/routes.ts';
import { connect } from './db/connect.ts';

const frontendPath = fileURLToPath(new URL('../../frontend/dist', import.meta.url));

export function createApp(options: { databasePath?: string; mode?: RerankMode } = {}) {
  const mode = options.mode ?? process.env.RERANK_MODE ?? 'demo';
  if (mode !== 'demo' && mode !== 'llm') throw new Error('RERANK_MODE must be demo or llm.');
  if (mode === 'llm' && (!process.env.OPENAI_API_KEY || !process.env.OPENAI_MODEL)) {
    throw new Error('LLM mode requires OPENAI_API_KEY and OPENAI_MODEL.');
  }
  const app = Fastify({ logger: import.meta.main });
  const database = connect(options.databasePath);
  app.addHook('onClose', async () => database.close());
  searchRoutes(app, database, mode);
  if (existsSync(frontendPath)) app.register(staticFiles, { root: frontendPath });
  return app;
}

if (import.meta.main) {
  const app = createApp();
  try {
    await app.listen({ host: '127.0.0.1', port: Number(process.env.PORT ?? 8000) });
  } catch (error) {
    await app.close();
    throw error;
  }
}
