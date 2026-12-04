
import chromadb
from sentence_transformers import SentenceTransformer

# Initialize database and embedding model
client = chromadb.PersistentClient(
    path="./data/chroma_db"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="support_documents"
)
def reset_collection():
    global collection

    client.delete_collection(name="support_documents")

    collection = client.create_collection(
        name="support_documents"
    )

    print("Old vector database collection cleared.")


def store_chunks(chunks):
    for index, chunk in enumerate(chunks):
        embedding = model.encode(chunk["text"]).tolist()

        collection.upsert(
            ids=[
                f'{chunk["source"]}_{chunk["page"]}_{chunk["section"]}_{index}'
            ],
            documents=[chunk["text"]],
            embeddings=[embedding],
            metadatas=[{
                "source": chunk["source"],
                "page": chunk["page"],
                "section": chunk.get("section", "General")
            }]
        )


def search_documents(query, top_k=5):
    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results
