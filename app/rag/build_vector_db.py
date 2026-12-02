
from app.rag.document_loader import load_medical_pdfs
from app.rag.text_splitter import split_text_into_chunks
from app.rag.vector_store import create_vector_store


def main():

    print("Loading medical documents...")

    documents = load_medical_pdfs()

    all_chunks = []

    print("Splitting medical text...")

    for document in documents:

        chunks = split_text_into_chunks(document["text"])

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "source": document["source"],
                "page": document["page"],
                "chunk_id": index,
                "text": chunk
            })

    print("Total chunks:", len(all_chunks))

    print("\nCreating medical vector database...")

    collection = create_vector_store(all_chunks)

    print("\nSUCCESS!")
    print("Stored medical chunks:", collection.count())


if __name__ == "__main__":
    main()
