import re

def clean_ocr_text(text):
    """
    Cleans raw OCR text by removing extra spaces, symbols, and artifacts.
    """
    if not text:
        return ""
        
    # Remove extra newlines and spaces
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r' +', ' ', text)
    
    # Remove non-printable artifacts / weird symbols often found in OCR
    # (Keeps basic punctuation and Alpha-numeric characters)
    text = re.sub(r'[^\x20-\x7E\n]', '', text)
    
    return text.strip()
