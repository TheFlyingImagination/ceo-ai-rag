from qdrant_client import QdrantClient

COLLECTION_NAME = "ceo_knowledge"

client = QdrantClient(host="10.0.0.2", port=6333)

def search_vectors(query_vector, limit=5):
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True
    )
    return results.points

if __name__ == "__main__":

    from retrieval.query_embedder import embed_query

    query = "What does a CEO need to be effective?"

    print("Embedding query...")

    query_vector = embed_query(query)

    print("Searching vector database...")

    results = search_vectors(query_vector)

    print("\nTop Results:\n")

    for r in results:

        print("Score:", r.score)
        print("Source:", r.payload["source"])
        print("Text preview:", r.payload["text"][:200])
        print("\n-------------------\n")