from flask import Blueprint, request, jsonify
from services.embedding_service import embedding_service
from services.retrieval_service import retrieval_service
from services.llm_service import llm_service
from utils.prompt_builder import prompt_builder
from utils.cache import embedding_cache, llm_cache

ask_bp = Blueprint("ask", __name__)

@ask_bp.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    
    if not data or "question" not in data:
        return jsonify({"error": "Missing 'question' in request body"}), 400
        
    question = data["question"].strip()
    if not question:
        return jsonify({"error": "Empty question provided"}), 400

    # 1. Generate Embedding (with cache)
    embedding = embedding_cache.get(question)
    if embedding is None:
        try:
            embedding = embedding_service.generate_embedding(question)
            embedding_cache.put(question, embedding)
        except Exception as e:
            return jsonify({"error": f"Failed to generate embedding: {str(e)}"}), 500

    # 2. Vector Search
    try:
        relevant_chunks = retrieval_service.search_similar_chunks(embedding)
    except Exception as e:
        return jsonify({"error": f"Database retrieval failed: {str(e)}"}), 500

    # 3. Build Prompt
    final_prompt = prompt_builder.build_final_prompt(question, relevant_chunks)
    
    # 4. Query LLM (with cache)
    cache_key = f"llm_{hash(final_prompt)}"
    answer = llm_cache.get(cache_key)
    if answer is None:
        answer = llm_service.query_llm(final_prompt)
        llm_cache.put(cache_key, answer)

    # 5. Extract sources
    sources = list(set([chunk["page"] for chunk in relevant_chunks]))
    
    return jsonify({
        "answer": answer,
        "sources": sources
    })
