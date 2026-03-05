def chunk_text(text, page_number, chunk_size=300, overlap=50):
    """
    Splits text into chunks of defined word count with overlap.
    Returns a list of dicts with text and metadata.
    """
    words = text.split()
    chunks = []
    
    if not words:
        return []

    # If document is very short, return as one chunk
    if len(words) <= chunk_size:
        return [{
            "text": text,
            "page_number": page_number
        }]

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        
        chunk_text = " ".join(chunk_words)
        chunks.append({
            "text": chunk_text,
            "page_number": page_number
        })
        
        start += (chunk_size - overlap)
        
    return chunks
