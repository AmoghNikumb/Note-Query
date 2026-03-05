from services.llm_service import query_llm

def generate_document_summary(all_text):
    """
    Generates a list of bullet points highlighting key information from the document.
    """
    # For very large documents, we might only use top N words
    summary_context = all_text[:2000] # Limit context for summary
    
    prompt = f"""You are an expert at summarizing handwritten notes.
Based on the following document context, provide 4-5 key highlights in short bullet points.
Return only the bullet points.

Context:
{summary_context}
"""

    # We reuse query_llm logic but with a direct call to Ollama for simplicity
    import requests
    payload = {
        "model": "mistral",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post("http://localhost:11434/api/generate", json=payload, timeout=60)
        response.raise_for_status()
        summary_text = response.json().get('response', '')
        
        # Split by newlines and clean
        points = [p.strip('- ').strip() for p in summary_text.split('\n') if p.strip()]
        return points[:5]
    except:
        return ["Summary not available. (Is Ollama running?)"]
