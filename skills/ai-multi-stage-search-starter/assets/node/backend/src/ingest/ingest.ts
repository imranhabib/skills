import { seedAdapter } from '../adapters/source/seed.ts';
import { connect } from '../db/connect.ts';
import { upsertDocuments } from '../db/store.ts';
import { enrich } from '../enrich/pipeline.ts';
import { embed } from '../retrieval/embedding.ts';

export async function ingest(path?: string): Promise<number> {
  const records = seedAdapter.load().map(enrich);
  const embeddings = await embed(records.map(({ title, summary }) => `${title}\n${summary}`));
  const database = connect(path);
  try {
    upsertDocuments(database, records.map((record, index) => ({ ...record, embedding: embeddings[index] })));
    return records.length;
  } finally {
    database.close();
  }
}

if (import.meta.main) {
  console.log(`Seeded ${await ingest()} records.`);
}
