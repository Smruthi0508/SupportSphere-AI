
from src.rag.retriever import index_documents, retrieve_context

print("\n--- INDEXING POLICY DOCUMENTS ---")
index_documents()

print("\n--- TESTING POLICY RETRIEVAL ---")
question = "Can a customer get a refund after 45 days for a defective laptop?"

context = retrieve_context(question)

print("\nRETRIEVED CONTEXT:\n")
print(context)
