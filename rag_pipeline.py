from langchain_ollama import OllamaLLM


def get_llm():
    return OllamaLLM(model="llama3")


def generate_answer(question, context):
    llm = get_llm()

    prompt = f"""
Answer the question using only the given PDF context.

Context:
{context}

Question:
{question}

Answer:
"""

    return llm.invoke(prompt)