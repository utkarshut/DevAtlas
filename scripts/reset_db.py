from app.vector_store import get_qdrant_client
from app.config import COLLECTION_NAME

client = get_qdrant_client()
client.delete_collection(COLLECTION_NAME)
print("Collection reset")