CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS documents (
    id              SERIAL PRIMARY KEY,
    name_file       TEXT NOT NULL,
    hash_content    TEXT NOT NULL,
    model_embedding TEXT NOT NULL,
    processed_on      TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS chunks (
    id              SERIAL PRIMARY KEY,
    document_id     INTEGER NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
    position        INTEGER NOT NULL,
    masked_text     TEXT NOT NULL,
    embedding       vector(384) NOT NULL
);
