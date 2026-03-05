import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "mistral" # Users can configure this in config.py or env

def query_llm(question, context_chunks, model_name=DEFAULT_MODEL):
    """
    Constructs a prompt with context and sends it to the local Ollama instance.
    """
    # Build context string
    context_text = "\n\n".join([f"Source Page {c['page_number']}: {c['text']}" for c in context_chunks])
    
    prompt = f"""You are a study assistant.

Answer ONLY using the provided notes.

If the notes do not contain the answer say:
"I don’t have enough information in the notes."

Context:
{context_text}

Question:
{question}

Return your response in this exact format:
Answer: [Your concise answer]
Source Page: [The page number where you found this]
Confidence Score: [A score between 0 and 1]
"""

    payload = {
        "model": model_name,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        
        result_text = response.json().get('response', '')
        
        # Basic parsing of the structured response
        # Logic to extract Answer, Page, and Confidence from the LLM text
        answer = "I don’t have enough information in the notes."
        source_page = None
        confidence = 0.0
        
        if "Answer:" in result_text:
            answer = result_text.split("Answer:")[1].split("Source Page:")[0].strip()
        
        if "Source Page:" in result_text:
            try:
                page_str = result_text.split("Source Page:")[1].split("Confidence Score:")[0].strip()
                source_page = int(''.join(filter(str.isdigit, page_str)))
            except:
                pass
                
        if "Confidence Score:" in result_text:
            try:
                conf_str = result_text.split("Confidence Score:")[1].split("\n")[0].strip()
                confidence = float(conf_str)
            except:
                pass

        return {
            "answer": answer,
            "source_page": source_page,
            "confidence": confidence
        }
    except Exception as e:
        print(f"LLM Error: {e}")
        return {
            "error": "Local LLM service (Ollama) is not responding. Please ensure Ollama is running.",
            "answer": "Error connecting to AI model.",
            "source_page": None,
            "confidence": 0
        }
