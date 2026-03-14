import ollama

client=ollama.Client(host="http://10.0.0.3:11434")

def embed_chunks(chunks):
    embeddings = []
    for chunk in chunks:
        response = client.embeddings(
            model="nomic-embed-text",
            prompt=chunk
        )
        embeddings.append(response["embedding"])
    return embeddings


