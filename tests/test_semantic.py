import numpy as np
import ollama

from ingestion.pdf_loader import load_pdfs
from ingestion.chunker import chunk_text

client = ollama.Client(host="http://10.0.0.3:11434")

folder = "data/DocumentacionEmpresarial"

documents = load_pdfs(folder)

# solo usamos 1 documento para test
doc = documents[0]

chunks = chunk_text(doc["text"])

chunks = chunks[:20]  # limitar para prueba

print("Chunks loaded:", len(chunks))


def embed(text):
    response = client.embeddings(
        model="nomic-embed-text",
        prompt=text
    )
    return response["embedding"]


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


print("Creating embeddings...")

chunk_embeddings = []

for chunk in chunks:
    vector = embed(chunk)
    chunk_embeddings.append(vector)

print("Embeddings created:", len(chunk_embeddings))


# -------- query --------

query = "How should a CEO motivate employees?"

print("\nQuery:", query)

query_embedding = embed(query)


scores = []

for i, vector in enumerate(chunk_embeddings):
    similarity = cosine_similarity(query_embedding, vector)

    scores.append((similarity, chunks[i]))


scores.sort(reverse=True)


print("\nTop results:\n")

for score, text in scores[:3]:
    print("Score:", score)
    print(text[:300])
    print("\n-----------------\n")