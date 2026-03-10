import os
from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from openai import OpenAI

# Load env variables
load_dotenv()

client_llm = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Embedding model
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")

# Qdrant client
client = QdrantClient("localhost", port=6333)

collection_name = "devatlas"


def ask_question(question):
    # Convert query to vector
    query_vector = embeddings.embed_query(question)

    # Retrieve relevant docs
    search_result = client.search(
        collection_name=collection_name,
        query_vector=query_vector,
        limit=10
    )
    top_chunks = search_result[:5]
    context_chunks = []
    sources = []

    for result in top_chunks:
        print("\n--- RETRIEVED ---")
        print(result.payload["metadata"]["source"])
        print(result.payload["page_content"][:300])
        context_chunks.append(f"File: {result.payload['metadata']['source']}\n{result.payload['page_content']}")
        sources.append(result.payload["metadata"]["source"])

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are an internal engineering assistant.

Use ONLY the context below to answer the question.
If the answer is not in the context say:
"Not found in documentation."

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
        temperature=0,
    )

    answer = response.choices[0].message.content

    return answer, sources


if __name__ == "__main__":
    user_question = input("Ask DevAtlas: ")

    answer, sources = ask_question(user_question)

    print("\nAnswer:\n")
    print(answer)

    print("\nSources:")
    for s in set(sources):
        print("-", s)