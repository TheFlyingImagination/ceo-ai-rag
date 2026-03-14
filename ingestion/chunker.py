def chunk_text(text, size=500, overlap=100):
    words = text.split()
    chunks = []

    step = size - overlap

    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + size])
        chunks.append(chunk)

        if i + size >= len(words):
            break

    return chunks
if __name__ == "__main__":
    sample_text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 20  # Sample text for testing
    chunks = chunk_text(sample_text, size=10)
    for idx, chunk in enumerate(chunks):
        print(f"Chunk {idx + 1}:\n{chunk}\n")