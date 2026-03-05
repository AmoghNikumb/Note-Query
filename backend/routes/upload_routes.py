import os
import uuid
import shutil
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename

from database.db import get_db
from services.pdf_service import pdf_to_images
from services.ocr_service import perform_ocr
from services.text_cleaner import clean_ocr_text
from services.chunk_service import chunk_text
from services.embedding_service import generate_embeddings

upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/upload', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if not file.filename.lower().endswith('.pdf'):
        return jsonify({"error": "Only PDF files allowed"}), 400

    filename = secure_filename(file.filename)
    document_id = str(uuid.uuid4())
    upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], document_id)
    os.makedirs(upload_dir, exist_ok=True)
    
    pdf_path = os.path.join(upload_dir, filename)
    file.save(pdf_path)

    try:
        # 1. Convert PDF to images
        temp_img_dir = os.path.join(upload_dir, 'images')
        image_data = pdf_to_images(pdf_path, temp_img_dir)
        
        # 2. Extract and clean text per page
        all_chunks = []
        full_doc_text = ""
        
        for page_num, img_path in image_data:
            raw_text = perform_ocr(img_path)
            clean_text = clean_ocr_text(raw_text)
            full_doc_text += clean_text + " "
            
            # Chunking
            page_chunks = chunk_text(clean_text, page_num)
            all_chunks.extend(page_chunks)
        
        if not all_chunks:
            return jsonify({"error": "No text could be extracted from the PDF. Ensure it contains legible text or handwriting."}), 422

        # 3. Generate Embeddings for all chunks
        chunk_texts = [c['text'] for c in all_chunks]
        embeddings = generate_embeddings(chunk_texts)
        
        # 4. Save to Database
        db = get_db()
        with db.cursor() as cur:
            # Save Document
            cur.execute(
                "INSERT INTO documents (id, name, page_count) VALUES (%s, %s, %s)",
                (document_id, filename, len(image_data))
            )
            
            # Save Chunks
            for i, chunk in enumerate(all_chunks):
                cur.execute(
                    "INSERT INTO chunks (document_id, page_number, text, embedding) VALUES (%s, %s, %s, %s)",
                    (document_id, chunk['page_number'], chunk['text'], str(embeddings[i]))
                )
        
        # Clean up images after processing to save space (optional, but good for local)
        shutil.rmtree(temp_img_dir)

        return jsonify({
            "document_id": document_id,
            "document_name": filename,
            "pages": len(image_data)
        }), 200

    except Exception as e:
        # Cleanup on failure
        if os.path.exists(upload_dir):
            shutil.rmtree(upload_dir)
        print(f"Ingestion Error: {e}")
        return jsonify({"error": str(e)}), 500
