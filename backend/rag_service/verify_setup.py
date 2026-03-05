import sys
import os

# Add parent directory to path to import rag_service
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from db import db_manager
    from services.embedding_service import embedding_service
    from services.llm_service import llm_service
    print("Imports successful.")
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def test_db():
    print("Testing DB connection...")
    try:
        db_manager.initialize_pool()
        print("DB connection successful.")
    except Exception as e:
        print(f"DB connection failed: {e}")

def test_embedding():
    print("Testing embedding generation...")
    try:
        text = "This is a test question."
        vector = embedding_service.generate_embedding(text)
        print(f"Embedding successful. Dimension: {len(vector)}")
    except Exception as e:
        print(f"Embedding failed: {e}")

def test_llm_ping():
    print("Testing LLM API availability (ping only)...")
    # This will likely fail if LM Studio isn't running, but we'll try to catch the error gracefully
    try:
        from config import Config
        import requests
        response = requests.get(Config.LM_STUDIO_API_URL.replace("/chat/completions", ""), timeout=2)
        print(f"LLM API ping response: {response.status_code}")
    except Exception as e:
        print(f"LLM API ping failed (is LM Studio running?): {e}")

if __name__ == "__main__":
    test_db()
    test_embedding()
    test_llm_ping()
