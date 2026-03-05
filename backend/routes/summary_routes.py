from flask import Blueprint, request, jsonify
from database.db import get_db
from services.summary_service import generate_document_summary

summary_bp = Blueprint('summary', __name__)

@summary_bp.route('/summary', methods=['GET'])
def get_summary():
    document_id = request.args.get('document_id')
    if not document_id:
        return jsonify({"error": "Missing document_id"}), 400

    try:
        db = get_db()
        with db.cursor() as cur:
            # Fetch representative chunks for summary
            cur.execute(
                "SELECT text FROM chunks WHERE document_id = %s LIMIT 10",
                (document_id,)
            )
            rows = cur.fetchall()
            
        if not rows:
            return jsonify({"error": "Document not found"}), 404
            
        all_text = " ".join([r['text'] for r in rows])
        summary_points = generate_document_summary(all_text)
        
        return jsonify({
            "summary": summary_points
        }), 200

    except Exception as e:
        print(f"Summary Error: {e}")
        return jsonify({"error": str(e)}), 500
