from pdfreader import read_pdf
from chunker import chunk_pages
from embedder import embed_chunks
from vectorstore import store_in_pinecone
from dotenv import load_dotenv
import os

load_dotenv()

pdf_path = os.getenv("BASE_DIR")

def run():
    pages = read_pdf(pdf_path)
    chunks = chunk_pages(pages, chunk_size = 900, chunk_overlap = 150)
    embeded_chunks = embed_chunks(chunks)
    store_in_pinecone(chunks, embeded_chunks, namespace="")

if __name__ == "__main__":
    run()