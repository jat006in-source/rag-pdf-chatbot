
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def build_prompt(question, retrieved_chunks):
    context = ""

    for chunk in retrieved_chunks:
        context += (
            f"\nSource: {chunk.get('source', 'Unknown')}"
            f"\nPage: {chunk.get('page', 'Unknown')}"
            f"\nContent: {chunk.get('text', '')}\n"
        )

    prompt = f"""
You are AskMyNotes, an AI assistant that answers questions
using the user's uploaded PDF documents.

Rules:
1. Answer using only the provided context.
2. Do not invent information.
3. If the answer is not in the context, say:
   "I don't know based on the uploaded documents."
4. Keep answers clear and easy to understand.

Context:
{context}

Question:
{question}

Answer:
"""
    return prompt


def generate_answer(question, retrieved_chunks):
    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    if not api_key or not model:
        raise ValueError("LLM_API_KEY and LLM_MODEL must be configured.")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url or None
    )

    prompt = build_prompt(question, retrieved_chunks)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()
