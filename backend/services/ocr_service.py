import os
import io
import logging
try:
    from google.cloud import vision
except ImportError:
    vision = None

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize EasyOCR reader lazily to avoid loading models on startup if not needed
_easyocr_reader = None

def get_easyocr_reader():
    global _easyocr_reader
    if _easyocr_reader is None:
        import easyocr
        logger.info("Initializing EasyOCR fallback...")
        _easyocr_reader = easyocr.Reader(['en'])
    return _easyocr_reader

def perform_ocr(image_path):
    """
    Performs OCR on a single image.
    Attempts to use Google Vision API first.
    Falls back to EasyOCR if Google Vision API fails (e.g., due to credential issues).
    """
    try:
        if vision is None:
            raise Exception("Google Cloud Vision library not installed.")
            
        client = vision.ImageAnnotatorClient()

        with io.open(image_path, 'rb') as image_file:
            content = image_file.read()

        image = vision.Image(content=content)
        
        # Use document_text_detection for dense text/handwriting
        response = client.document_text_detection(image=image)
        
        if response.error.message:
            raise Exception(f"Google Vision API Error: {response.error.message}")

        if response.full_text_annotation:
            return response.full_text_annotation.text
        return ""
        
    except Exception as e:
        logger.warning(f"Google Vision API failed: {e}. Falling back to EasyOCR.")
        try:
            reader = get_easyocr_reader()
            result = reader.readtext(image_path, detail=0)
            return " ".join(result)
        except Exception as fallback_e:
            logger.error(f"EasyOCR fallback also failed: {fallback_e}")
            raise Exception(f"OCR completely failed. Vision API Error: {e.args[0] if e.args else str(e)}, EasyOCR Error: {fallback_e}")
