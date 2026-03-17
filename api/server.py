from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from retrieval.query_embedder import embed_query
from retrieval.search import search_vectors
from retrieval.context_builder import build_context
from generation.answer_generator import generate_answer 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

@app.post("/query")
def handle_query(request: QueryRequest):
    query = request.query
    print("Received query:", query)
    print("Embedding query...")
    vector = embed_query(query)
    print("Searching knowledge base...")
    results = search_vectors(vector)
    print("Building context...")
    context = build_context(results)
    print("Generating answer...")
    answer = generate_answer(query, context)
    print("Answer generated.")

    return {"query": query, "answer": answer}