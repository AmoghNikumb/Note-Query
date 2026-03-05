import os
import fitz  # PyMuPDF

def pdf_to_images(pdf_path, output_folder):
    """
    Converts each page of a PDF into an image and saves it to the output folder.
    Returns a list of image paths.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder, exist_ok=True)
    
    # Open PDF with PyMuPDF
    doc = fitz.open(pdf_path)
    
    image_paths = []
    for i in range(len(doc)):
        page = doc[i]
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom for better resolution
        
        page_num = i + 1
        image_name = f"page_{page_num}.jpg"
        image_path = os.path.join(output_folder, image_name)
        
        pix.save(image_path)
        image_paths.append((page_num, image_path))
    
    doc.close()
    return image_paths
