from ingestion.pdf_loader import load_pdfs
from ingestion.chunker import chunk_text
from ingestion.embedder import embed_chunks
from ingestion.vector_store import create_collection, store_embeddings

folder = "data/DocumentacionEmpresarial"

print("Loading PDFs...")
documents = load_pdfs(folder)

print("Creating collection if needed...")
create_collection()

for doc in documents:

    source = doc["source"]
    text = doc["text"]

    print("\nProcessing:", source)

    chunks = chunk_text(text, size=400, overlap=100)

    print("Chunks created:", len(chunks))

    embeddings = embed_chunks(chunks)

    print("Embeddings generated:", len(embeddings))

    store_embeddings(chunks, embeddings, source)