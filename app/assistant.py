import os
from openai import OpenAI
from dotenv import load_dotenv

from app.retrieval import hybrid_search

load_dotenv()

client_llm = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_question(question):

    search_results = hybrid_search(question)

    context_chunks = []
    sources = []

    for result in search_results:
        #print("\n--- RETRIEVED ---")
        #print(result["metadata"]["source"])
        #print(result["page_content"][:300])
        context_chunks.append(
            f"File: {result['metadata']['source']}\n"
            f"{result['page_content']}"
        )
        sources.append(result["metadata"]["source"])
    
    context = "\n\n".join(context_chunks)
    context += "\n\nIMPORTANT: Answer concisely. Avoid long explanations."
    prompt = f"""
You are a senior software architect.

Answer in a STRICT structured and concise format.

Rules:
- NO paragraphs
- Use short bullet points
- Be direct and technical
- Avoid explanations unless necessary
- Focus on SIGNAL, not verbosity

Format:

1. Documentation:
- key points only

2. Code:
- specific implementations
- mention file names if possible

3. Pattern:
- architectural or performance insight

Context:
{context}

Question:
{question}
"""

    response = client_llm.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a precise engineering assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0
    )

    answer = response.choices[0].message.content

    return answer, list(set(sources))