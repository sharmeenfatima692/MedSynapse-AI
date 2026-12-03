
import os
import uuid
import streamlit as st
import chromadb
from dotenv import load_dotenv
load_dotenv()

from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

# Existing local ChromaDB
CHROMA_PATH = "data/processed/chroma_db"
COLLECTION_NAME = "medical_knowledge"

# Embedding model already used in your project
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
VECTOR_SIZE = 384


def get_qdrant_client():
    url = os.getenv("QDRANT_URL") or st.secrets["QDRANT_URL"]
    api_key = os.getenv("QDRANT_API_KEY") or st.secrets["QDRANT_API_KEY"]

    return QdrantClient(url=url, api_key=api_key)


def create_qdrant_collection(client):
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE
            )
        )


def migrate_existing_chroma():
    """Copy existing ChromaDB chunks to Qdrant. Does not read the PDF."""

    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

    old_collection = chroma_client.get_collection(
        name=COLLECTION_NAME
    )

    qdrant = get_qdrant_client()
    create_qdrant_collection(qdrant)

    total = old_collection.count()
    print("Existing Chroma chunks:", total)

    batch_size = 100

    for start in range(0, total, batch_size):
        data = old_collection.get(
            limit=batch_size,
            offset=start,
            include=["documents", "metadatas"]
        )

        documents = data["documents"]
        metadatas = data["metadatas"]
        ids = data["ids"]

        vectors = embedding_model.encode(
            documents,
            normalize_embeddings=True
        ).tolist()

        points = []

        for i, document in enumerate(documents):
            points.append(
                models.PointStruct(
                    id=str(uuid.uuid5(uuid.NAMESPACE_DNS, ids[i])),
                    vector=vectors[i],
                    payload={
                        "text": document,
                        **(metadatas[i] or {})
                    }
                )
            )

        qdrant.upsert(
            collection_name=COLLECTION_NAME,
            points=points,
            wait=True
        )

        print(f"Uploaded {min(start + len(points), total)}/{total}")

    print("Migration complete!")


def create_vector_store(chunks):
    """Store newly supplied chunks in Qdrant."""

    client = get_qdrant_client()
    create_qdrant_collection(client)

    for start in range(0, len(chunks), 100):
        batch = chunks[start:start + 100]

        documents = [item["text"] for item in batch]
        vectors = embedding_model.encode(
            documents,
            normalize_embeddings=True
        ).tolist()

        points = []

        for i, item in enumerate(batch):
            points.append(
                models.PointStruct(
                    id=str(uuid.uuid5(
                        uuid.NAMESPACE_DNS,
                        f"chunk_{start + i}"
                    )),
                    vector=vectors[i],
                    payload={
                        "text": item["text"],
                        "source": item["source"],
                        "page": item["page"],
                        "chunk_id": item["chunk_id"]
                    }
                )
            )

        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points,
            wait=True
        )

    return client.get_collection(COLLECTION_NAME)


def retrieve_relevant_chunks(query, k=5):
    client = get_qdrant_client()

    if not client.collection_exists(COLLECTION_NAME):
        raise RuntimeError(
            "Medical knowledge collection is not yet migrated to Qdrant."
        )

    query_vector = embedding_model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=k,
        with_payload=True
    )

    retrieved_chunks = []

    for point in results.points:
        similarity = point.score

        if similarity >= 0.40:
            payload = point.payload

            retrieved_chunks.append({
                "text": payload["text"],
                "metadata": {
                    "source": payload.get("source"),
                    "page": payload.get("page"),
                    "chunk_id": payload.get("chunk_id")
                },
                "distance": 1 - similarity
            })

    return retrieved_chunks

