from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import uuid

# connect to qdrant
client = QdrantClient(host="10.0.0.2", port=6333)

COLLECTION_NAME = "ceo_knowledge"

def create_collection():

    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=768,
                distance=Distance.COSINE
            )
        )
        print ("Collection created:", COLLECTION_NAME)
    else:
        print("Collection already exists:", COLLECTION_NAME)

def store_embeddings(chunks, embeddings, source):

    points = []

    for i, (chunk, vector) in enumerate(zip(chunks, embeddings)):

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={
                    "text": chunk,
                    "source": source,
                    "chunk_id": i
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print("Stored", len(points), "vectors")

if __name__ == "__main__":
    print("Testing Qdrant connection...")

    create_collection()

    test_chunks = [
        "A CEO should motivate employees through vision and incentives.",
        "Leadership requires strategic thinking and communication.",
        "Companies scale faster when teams align around goals."
        ]

        # fake embeddings (768 dimensions like nomic-embed-text)
    import random

    test_embeddings = [
            [random.random() for _ in range(768)]
            for _ in test_chunks
    ]

    store_embeddings(test_chunks, test_embeddings, "test_document")

    print("Test complete")

