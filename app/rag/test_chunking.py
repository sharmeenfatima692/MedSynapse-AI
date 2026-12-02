
from app.rag.document_loader import load_medical_pdfs
from app.rag.text_splitter import split_text_into_chunks


def main():

    print("Loading medical PDFs...")

    documents = load_medical_pdfs()

    print(f"Total pages loaded: {len(documents)}")

    all_chunks = []

    for document in documents:

        chunks = split_text_into_chunks(document["text"])

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "source": document["source"],
                "page": document["page"],
                "chunk_id": index,
                "text": chunk
            })

    print(f"Total chunks created: {len(all_chunks)}")

    if all_chunks:
        print("\nSample chunk:")
        print(all_chunks[0]["text"][:500])


if __name__ == "__main__":
    main()
