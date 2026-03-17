from retrieval.query_embedder import embed_query
from retrieval.search import search_vectors
from retrieval.context_builder import build_context
from generation.answer_generator import generate_answer

query = input("Ask a question: ")

print("Embedding query...")
vector = embed_query(query)

print("Searching knowledge base...")
results = search_vectors(vector)

print("Building context...")
context = build_context(results)

print("Generating answer...")
answer = generate_answer(query, context)

print("\nAnswer:\n")
print(answer)