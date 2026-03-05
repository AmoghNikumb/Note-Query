import json
from database.db import get_db

def retrieve_relevant_chunks(question_embedding, document_id, limit=3):
    """
    Performs a vector search in PostgreSQL (pgvector) to find the top k relevant chunks.
    """
    db = get_db()
    
    # Query using cosine similarity (<-> operator for Euclidean distance, 
    # but with normalized vectors it maps to cosine if using <=> or similar)
    # Using L2 distance <-> as requested in prompt template
    query = """
    SELECT text, page_number, (embedding <-> %s::vector) as distance
    FROM chunks
    WHERE document_id = %s
    ORDER BY distance ASC
    LIMIT %s;
    """
    
    with db.cursor() as cur:
        # Convert list to string format for pgvector
        cur.execute(query, (str(question_embedding), document_id, limit))
        results = cur.fetchall()
    
    return results
