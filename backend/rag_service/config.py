import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask settings
    FLASK_APP = os.getenv("FLASK_APP", "app.py")
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    PORT = int(os.getenv("PORT", 5000))

    # Database settings
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_NAME = os.getenv("DB_NAME", "postgres")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASS = os.getenv("DB_PASS", "postgres")
    DB_PORT = os.getenv("DB_PORT", "5432")

    # Embedding settings
    EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION = 384

    # LLM settings
    LM_STUDIO_API_URL = os.getenv("LM_STUDIO_API_URL", "http://localhost:1234/v1/chat/completions")
    LLM_MODEL_NAME = os.getenv("LLM_MODEL_NAME", "local-model")
    LLM_TEMPERATURE = 0.2

    # RAG settings
    TOP_K_CHUNKS = 5
