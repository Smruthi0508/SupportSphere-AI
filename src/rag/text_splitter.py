
def split_documents(documents, chunk_size=800, overlap=150):
    chunks = []

    for document in documents:
        text = document["text"]

        start = 0

        while start < len(text):
            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document["page"],
                    "section": document.get("section", "General")
                })

            start += chunk_size - overlap

    return chunks
