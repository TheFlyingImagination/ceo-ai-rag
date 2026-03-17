def build_context(results, max_chars=3000):

    context = ""

    for r in results:
        text = r.payload["text"]
        source = r.payload["source"]

        entry = f"[Source: {source}]\n{text}\n\n"

        if len(context) + len(entry) > max_chars:
            break

        context += entry

    return context

if __name__ == "__main__":

    from retrieval.query_embedder import embed_query
    from retrieval.search import search_vectors

    query = "What makes a startup successful?"

    vector = embed_query(query)

    results = search_vectors(vector)

    context = build_context(results)

    print(context)
    print(len(context))