from ingestion.pdf_loader import load_pdfs
from ingestion.chunker import chunk_text

folder = "data/DocumentacionEmpresarial"
documents = load_pdfs(folder)

print("Documents loaded:", len(documents))

for doc in documents:

    source = doc["source"]
    text = doc["text"]

    word_count = len(text.split())
    chunks = chunk_text(text, size=400, overlap=100)

    print("\n=================================")
    print("File:", source)
    print("Word count:", word_count)
    print("Number of chunks:", len(chunks))

    if chunks:
        print("First chunk preview:")
        print(chunks[0][:200], "...")
    else:
        print("⚠️  Problem file detected:", source)