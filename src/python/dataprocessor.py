from pdfreader import read_pdf
from chunker import chunk_pages
from embedder import embed_chunks
from vectorstore import store_in_pinecone
from typing import List

pdf_path = "../resources/JD-AI.pdf"  # Path to your PDF file

def run():

    pages = read_pdf(pdf_path)
    
    chunks = chunk_pages(pages)

    embeddings = embed_chunks(chunks)
   
    store_in_pinecone(chunks,embeddings)

if __name__ == "__main__":
    run()
