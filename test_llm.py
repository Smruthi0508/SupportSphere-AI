
from src.agents.support_crew import run_support_crew
from src.rag.retriever import retrieve_context

query = (
    "I purchased a laptop 45 days ago. "
    "It is not working. Can I get a refund?"
)

print("\n--- RETRIEVING POLICY DOCUMENTS ---")

context = retrieve_context(query)

print("\n--- CONTEXT SENT TO AGENTS ---")
print(context)

print("\n--- RUNNING SUPPORT AGENTS ---")

result = run_support_crew(query, context)

print("\nFINAL SUPPORT RESULT:\n")
print(result)
