import os
from pypdf import PdfReader

def read_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found in the path {pdf_path}")
    reader = PdfReader(pdf_path)
    pages = [page.extract_text() for page in reader.pages]
    return pages
