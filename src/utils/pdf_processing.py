import os
from pypdf import PdfReader, PdfWriter

def split_pdf_by_pages(pdf_path, output_dir):
    """Splits a PDF into single pages for granular OCR processing."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    reader = PdfReader(pdf_path)
    page_files = []
    
    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)
        output_filename = os.path.join(output_dir, f"page_{i+1}.pdf")
        with open(output_filename, "wb") as out:
            writer.write(out)
        page_files.append(output_filename)
        
    return page_files

def count_pages(pdf_path):
    reader = PdfReader(pdf_path)
    return len(reader.pages)