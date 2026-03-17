from ingestion.pdf_loader import load_pdfs
from ingestion.chunker import chunk_text
from ingestion.embedder import embed_chunks


folder = "data/DocumentacionEmpresarial"

documents = load_pdfs(folder)

doc = documents[0]

chunks = chunk_text(doc["text"])

test_chunks = chunks[:3]

print("Testing with", len(test_chunks), "chunks")

embeddings = embed_chunks(test_chunks)

print("Embeddings created:", len(embeddings))
print("Vector size:", len(embeddings[0]))