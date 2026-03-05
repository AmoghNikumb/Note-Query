from flask import Blueprint, request, jsonify
from services.embedding_service import generate_single_embedding
from services.retrieval_service import retrieve_relevant_chunks
from services.llm_service import query_llm

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/ask', methods=['POST'])
def ask_question():
    data = request.get_json()
    question = data.get('question')
    document_id = data.get('document_id')

    if not question or not document_id:
        return jsonify({"error": "Missing question or document_id"}), 400

    try:
        # 1. Embed question
        q_embedding = generate_single_embedding(question)
        
        # 2. Retrieve relevant chunks from pgvector
        context_chunks = retrieve_relevant_chunks(q_embedding, document_id)
        
        if not context_chunks:
            return jsonify({
                "answer": "I don't have any record of this document in my database.",
                "source_page": None,
                "confidence": 0
            }), 404

        # 3. Query Local LLM (Ollama)
        result = query_llm(question, context_chunks)
        
        return jsonify(result), 200

    except Exception as e:
        print(f"Chat Error: {e}")
        return jsonify({"error": str(e)}), 500
