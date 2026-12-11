CREATE TABLE IF NOT EXISTS documents (
    id TEXT PRIMARY KEY NOT NULL,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    text TEXT NOT NULL,
    summary TEXT NOT NULL,
    source_url TEXT NOT NULL,
    tags TEXT NOT NULL,
    embedding TEXT NOT NULL
);
