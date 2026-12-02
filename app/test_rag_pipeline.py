
from app.rag.vector_store import retrieve_relevant_chunks
from app.agents.answer_generator import generate_medical_answer

# Test question
question = "What are the four chambers of the human heart and their functions?"

print("\nMEDSYNAPSE AI - RAG PIPELINE")
print("=" * 50)

# Step 1: Retrieve relevant medical information
retrieved_chunks = retrieve_relevant_chunks(question, k=5)

print("\nRETRIEVED MEDICAL INFORMATION")
print("=" * 50)


for i, chunk in enumerate(retrieved_chunks, 1):
    print(f"\nSource {i}: {chunk['metadata']['source']}")
    print(f"Page: {chunk['metadata']['page']}")
    print(f"Distance: {chunk['distance']:.4f}")
    print(chunk["text"][:300])

# Step 2: Generate medical answer
answer = generate_medical_answer(question, retrieved_chunks)

print("\nGENERATED MEDICAL ANSWER")
print("=" * 50)
print(answer)
