from sentence_transformers import SentenceTransformer

# Load model once for efficiency
model = SentenceTransformer('all-MiniLM-L6-v2')

def generate_embeddings(text_list):
    """
    Generates embeddings for a list of strings.
    Returns a list of vectors.
    """
    if not text_list:
        return []
    
    # Generate embeddings
    embeddings = model.encode(text_list)
    
    # Convert to list for database insertion
    return [e.tolist() for e in embeddings]

def generate_single_embedding(text):
    """
    Generates a single embedding for a string (utility for queries).
    """
    return model.encode(text).tolist()
