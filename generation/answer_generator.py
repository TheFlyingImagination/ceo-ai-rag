import ollama

client = ollama.Client("http://10.0.0.3:11434")

def generate_answer(question, context):

    prompt = f"""
You are a business advisor.

Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer clearly and concisely.
"""

    response = client.chat(
        model="llama3.2:latest",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    test_question = "How do startups achieve product market fit?"

    test_context = """
[Source: The Lean Startup]
Startups achieve product market fit when a product satisfies a strong market demand.
This usually requires continuous iteration based on user feedback.

[Source: Entrepreneurship Guide]
Product market fit occurs when customers consistently adopt and recommend the product.
"""

    print("Sending prompt to LLM...\n")

    answer = generate_answer(test_question, test_context)

    print("Question:\n", test_question)
    print("\nGenerated Answer:\n")
    print(answer)