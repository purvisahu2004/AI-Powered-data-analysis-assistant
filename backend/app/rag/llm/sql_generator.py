
from app.rag.retrieval import retrieve_relevant_documents
from app.rag.llm.prompt_builder import build_sql_prompt
from app.rag.llm.groq_client import generate_response


def generate_sql(question: str, top_k: int = 5):
    """
    Generate SQL using RAG-retrieved knowledge and Groq.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant knowledge
    retrieved_documents = retrieve_relevant_documents(
        question=question,
        top_k=top_k
    )

    if not retrieved_documents:
        return {
            "success": False,
            "stage": "retrieval",
            "error": "No relevant knowledge documents found."
        }

    # Step 2: Display retrieved knowledge for debugging
    print("\n========== RAG RETRIEVAL DEBUG ==========")
    print("User question:", question)
    print("Retrieved documents:", len(retrieved_documents))

    for index, document in enumerate(retrieved_documents, start=1):
        print(f"\nDocument {index}")
        print("Source:", document["metadata"]["source"])
        print("Distance:", document["distance"])
        print("Content:", document["content"][:500])

    print("=========================================\n")

    # Step 3: Build SQL generation prompt
    prompt = build_sql_prompt(
        question=question,
        retrieved_documents=retrieved_documents
    )

    # Step 4: Generate SQL
    response = generate_response(prompt)

    generated_sql = response.strip()

    # Step 5: Clean Markdown code fences if present
    if generated_sql.startswith("```"):
        generated_sql = (
            generated_sql
            .replace("```sql", "")
            .replace("```", "")
            .strip()
        )

    print("========== SQL GENERATION DEBUG ==========")
    print("Raw model response:", response)
    print("Cleaned SQL:", generated_sql)
    print("==========================================\n")

    # Step 6: Handle genuine abstention
    if generated_sql.strip() == "INSUFFICIENT_CONTEXT":
        return {
            "success": False,
            "stage": "generation",
            "error": "Insufficient database knowledge to generate SQL."
        }

    # Step 7: Return complete generation result
    return {
        "success": True,
        "question": question,
        "generated_sql": generated_sql,
        "retrieved_sources": [
            document["metadata"]["source"]
            for document in retrieved_documents
        ],
        "retrieved_chunks": [
            {
                "content": document["content"],
                "source": document["metadata"]["source"],
                "category": document["metadata"]["category"],
                "distance": document["distance"]
            }
            for document in retrieved_documents
        ]
    }
