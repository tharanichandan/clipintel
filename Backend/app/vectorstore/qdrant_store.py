from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer
import uuid

client = QdrantClient(":memory:")
COLLECTION_NAME = "video_chunks"
embedding_model = SentenceTransformer("BAAI/bge-small-en-v1.5")


def create_collection():
    collections = client.get_collections().collections
    existing = [c.name for c in collections]

    if COLLECTION_NAME not in existing:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )
        print("Collection Created")
    else:
        print("Collection Already Exists")


def store_chunk(text, video_id):
    embedding = embedding_model.encode(text)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding.tolist(),
                payload={
                    "text": text,
                    "video_id": video_id
                }
            )
        ]
    )

    print("Chunk Stored")


def search_chunks(query):
    query_embedding = embedding_model.encode(query)

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding.tolist(),
        limit=3
    )

    return results.points