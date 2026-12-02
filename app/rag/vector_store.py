
import chromadb
from chromadb.utils import embedding_functions


# Persistent vector database location
CHROMA_PATH = "data/processed/chroma_db"

# Initialize embedding model
embedding_function = (
    embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
)


def create_vector_store(chunks):

    client = chromadb.PersistentClient(
        path=CHROMA_PATH
    )

    collection = client.get_or_create_collection(
        name="medical_knowledge",
        embedding_function=embedding_function
    )

    if not chunks:
        print("No chunks available to store.")
        return collection

    batch_size = 100

    for start in range(0, len(chunks), batch_size):

        batch = chunks[start:start + batch_size]

        collection.upsert(
            ids=[
                f"chunk_{start + i}"
                for i in range(len(batch))
            ],
            documents=[
                item["text"] for item in batch
            ],
            metadatas=[
                {
                    "source": item["source"],
                    "page": item["page"],
                    "chunk_id": item["chunk_id"]
                }
                for item in batch
            ]
        )

    print("Medical vector database created successfully!")
    print("Total stored chunks:", collection.count())

    return collection

def get_vector_store():

    client = chromadb.PersistentClient(
        path=CHROMA_PATH
    )

    collection = client.get_collection(
        name="medical_knowledge",
        embedding_function=embedding_function
    )

    return collection


def retrieve_relevant_chunks(query, k=5):

    collection = get_vector_store()

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    results = collection.query(
        query_texts=[query],
        n_results=min(k, total_chunks),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_chunks = []

   
    for i, document in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][i]
        distance = results["distances"][0][i]

        if distance <= 0.6:
            retrieved_chunks.append({
                "text": document,
                "metadata": metadata,
                "distance": distance
            })

    return retrieved_chunks


    return retrieved_chunks

