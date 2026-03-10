from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en"
)

# Connect to Qdrant
client = QdrantClient("localhost", port=6333)

collection_name = "devatlas"

query = "Why did build performance improve?"

query_vector = embeddings.embed_query(query)

search_result = client.search(
    collection_name=collection_name,
    query_vector=query_vector,
    limit=3
)

print("\nTop Matching Documents:\n")

for i, result in enumerate(search_result, 1):
    print(f"Result {i}:")
    print(result.payload)
    print("-" * 40)