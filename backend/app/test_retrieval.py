
from app.rag.retrieval import retrieve_relevant_documents


questions = [
    "How can I calculate total revenue?",
    "Which tables are connected to the orders table?",
    "How can I find the top-selling products?",
    "How should cancelled orders be handled?"
]


for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = retrieve_relevant_documents(
        question=question,
        top_k=3
    )

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")

        print("Source:", result["metadata"]["source"])

        print("Distance:", round(result["distance"], 4))

        print("Content:")
        print(result["content"])
