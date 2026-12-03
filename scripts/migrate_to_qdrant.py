
import os
import uuid
import chromadb
from getpass import getpass
from qdrant_client import QdrantClient, models

CHROMA_PATH = "data/processed/chroma_db"
COLLECTION_NAME = "medical_knowledge"
BATCH_SIZE = 20

print("Connecting to existing ChromaDB...")

chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = chroma_client.get_collection(name=COLLECTION_NAME)

total = collection.count()
print("Existing chunks:", total)

if total == 0:
    raise RuntimeError("ChromaDB collection is empty.")

url = os.getenv("QDRANT_URL") or input("Enter Qdrant Cluster URL: ").strip()
api_key = os.getenv("QDRANT_API_KEY") or getpass("Enter Qdrant API Key: ")

qdrant = QdrantClient(
    url=url,
    api_key=api_key,
    timeout=120
)

if not qdrant.collection_exists(COLLECTION_NAME):
    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )

print("Starting migration...")

for start in range(0, total, BATCH_SIZE):
    data = collection.get(
        limit=BATCH_SIZE,
        offset=start,
        include=["documents", "metadatas", "embeddings"]
    )

    points = []

    for i, document in enumerate(data["documents"]):
        original_id = data["ids"][i]
        metadata = data["metadatas"][i] or {}
        vector = data["embeddings"][i].tolist()

        points.append(
            models.PointStruct(
                id=str(uuid.uuid5(uuid.NAMESPACE_DNS, original_id)),
                vector=vector,
                payload={
                    "text": document,
                    **metadata
                }
            )
        )

    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )

    print(f"Migrated {min(start + len(points), total)}/{total}")

print("\nMigration completed!")
print("Qdrant stored points:", qdrant.count(COLLECTION_NAME).count)
