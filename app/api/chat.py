
from app.rag.vector_store import retrieve_relevant_chunks
from app.agents.answer_generator import generate_medical_answer


def chat_with_medical_ai(question: str):

    if not question or not question.strip():
        return "Please enter a medical question."

    # Retrieve relevant medical information
    retrieved_chunks = retrieve_relevant_chunks(
        question,
        k=5
    )

    # Generate answer using Gemini
    answer = generate_medical_answer(
        question,
        retrieved_chunks
    )

    return answer

