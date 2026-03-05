from db import db_manager
from config import Config

class RetrievalService:
    @staticmethod
    def search_similar_chunks(embedding, top_k=Config.TOP_K_CHUNKS):
        # pgvector cosine distance operator is <=>
        query = """
        SELECT text, page
        FROM chunks
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
        """
        # embedding needs to be a string format that pgvector understands
        # e.g., '[0.1, 0.2, ...]'
        embedding_str = str(embedding)
        
        results = db_manager.execute_query(query, (embedding_str, top_k))
        
        # results will be a list of (text, page) tuples
        chunks = [{"text": r[0], "page": r[1]} for r in results]
        return chunks

retrieval_service = RetrievalService()
