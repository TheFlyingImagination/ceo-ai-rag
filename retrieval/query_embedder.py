import ollama

client=ollama.Client("http://10.0.0.3:11434")

def embed_query(query):

    response = client.embeddings(
        model="nomic-embed-text",
        prompt=query
    )

    return response["embedding"]

if __name__ == "__main__":
    test_query = "How do startups achieve product market fit"

    embedding = embed_query(test_query)
    
    print("Embedding lenght: ", len(embedding))
    print("First 10 numbers: ",embedding[:10])
    
