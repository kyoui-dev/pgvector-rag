import os

# postgres
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

# openai
EMBEDDING_MODEL = "text-embedding-3-small"

# hugging face
RERANKING_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"