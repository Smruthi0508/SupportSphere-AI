
from src.rag.document_loader import load_pdf_documents
from src.rag.text_splitter import split_documents
from src.rag.vector_store import (
    store_chunks,
    search_documents,
    reset_collection
)

def index_documents():
    documents = load_pdf_documents()

    if not documents:
        print("No PDF documents found.")
        return

    chunks = split_documents(documents)

    reset_collection()
    store_chunks(chunks)
    print(f"Successfully indexed {len(chunks)} chunks.")


def retrieve_context(question):
    results = search_documents(question)

    context = []

    if not results["documents"] or not results["documents"][0]:
        return "No relevant policy information found."

    for text, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        context.append(
            f"Source: {metadata['source']}, "
            f"Page: {metadata['page']}, "
            f"Section: {metadata.get('section', 'General')}\n"
            f"{text}"
        )

    return "\n\n".join(context)
