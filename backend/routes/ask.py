from flask import Blueprint, request, jsonify

ask_bp = Blueprint('ask', __name__)

@ask_bp.route('/ask', methods=['POST'])
def ask_question():
    data = request.get_json()
    
    question = data.get('question')
    document_id = data.get('document_id')

    if not question or not document_id:
        return jsonify({"error": "Missing question or document_id"}), 400

    # TODO: Phase 2 - Load configuration/models
    # TODO: Phase 2 - Call services/embeddings.py to embed question
    # TODO: Phase 2 - Call services/retrieval.py (query pgvector for document_id)
    # TODO: Phase 2 - Call services/llm_query.py (Ollama)

    # Mock static response satisfying the frontend contract exactly
    return jsonify({
        "answer": "This is a static mocked response. AI integration (OCR, Embeddings, LLM) is planned for the next phase.",
        "source_page": 1,
        "confidence": 0.95
    }), 200
