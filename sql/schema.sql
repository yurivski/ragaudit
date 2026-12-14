CREATE EXTETION IF NOT EXISTS   VECTOR;

CREATE TABLE IF NOT EXISTS documents (
    id              SERIAL PRIMARY KEY,
    name_file       TEXT NOT NULL,
    hash_content    TEXT NOT NULL,
    model_embedding TEXT NOT NULL,
    process_at      TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS chuncks (
    id              SERIAL PRIMARY KEY,
    document_id     INTEGER NOT NULL,
                    REFERENCES documents(id) ON DELETE CASCADE,
    position        INTEGER NOT NULL,
    text_mask       TEXT NOT NULL,
    embedding       vector(384) NOT NULL
);
