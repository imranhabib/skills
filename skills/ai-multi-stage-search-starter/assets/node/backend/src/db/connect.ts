import { mkdirSync, readFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { DatabaseSync } from 'node:sqlite';
import { fileURLToPath } from 'node:url';

export const databasePath = fileURLToPath(new URL('../../data/app.sqlite3', import.meta.url));

export function connect(path = databasePath): DatabaseSync {
  mkdirSync(dirname(path), { recursive: true });
  const database = new DatabaseSync(path);
  try {
    database.exec(readFileSync(new URL('./schema.sql', import.meta.url), 'utf8'));
    return database;
  } catch (error) {
    database.close();
    throw error;
  }
}
