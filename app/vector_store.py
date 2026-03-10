from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

from app.config import COLLECTION_NAME, QDRANT_HOST, QDRANT_PORT


def get_qdrant_client():
    return QdrantClient(QDRANT_HOST, port=QDRANT_PORT)


def ensure_collection():

    client = get_qdrant_client()

    if not client.collection_exists(COLLECTION_NAME):

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            ),
        )

        print("Collection created")

    else:
        print("Collection already exists")