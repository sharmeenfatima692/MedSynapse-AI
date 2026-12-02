
from app.rag.vector_store import retrieve_relevant_chunks

query = "What are the functions of the human heart?"

results = retrieve_relevant_chunks(query, k=5)

print("\nMEDICAL SEARCH RESULTS")
print("=" * 50)

for i, result in enumerate(results, 1):
    print(f"\nResult {i}")
    print("Source:", result["metadata"]["source"])
    print("Text:", result["text"][:500])
    print("Distance:", result["distance"])
