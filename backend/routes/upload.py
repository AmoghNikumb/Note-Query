import os
import uuid
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/upload', methods=['POST'])
def upload_pdf():
    # 1. Validate request
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if not file.filename.lower().endswith('.pdf'):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    # 2. Mock processing
    # TODO: Phase 2 - Save file to temp directory
    # TODO: Phase 2 - Call services/pdf_to_images.py
    # TODO: Phase 2 - Call services/google_ocr.py
    # TODO: Phase 2 - Call services/chunk_text.py
    # TODO: Phase 2 - Call services/embeddings.py
    # TODO: Phase 2 - Call services/store_chunks.py (PostgreSQL + pgvector)

    document_id = str(uuid.uuid4())

    # 3. Return target contract
    return jsonify({
        "document_id": document_id,
        "message": "Upload successful"
    }), 200
