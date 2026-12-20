
from app.rag.llm.query_service import answer_database_question


question = "What are the top 5 selling products?"

result = answer_database_question(question)

print("\n" + "=" * 60)
print("USER QUESTION:")
print(question)

if result["success"]:

    print("\n" + "=" * 60)
    print("GENERATED SQL:")
    print(result["generated_sql"])

    print("\n" + "=" * 60)
    print("RETRIEVED SOURCE CHUNKS:")

    for index, chunk in enumerate(
        result["retrieved_chunks"], start=1
    ):
        print(f"\nCHUNK {index}")
        print("Source:", chunk["source"])
        print("Category:", chunk["category"])
        print("Distance:", chunk["distance"])
        print("\nContent:")
        print(chunk["content"])
        print("-" * 60)

    print("\n" + "=" * 60)
    print("DATABASE RESULTS:")

    for row in result["data"]:
        print(row)

    print("\nTOTAL ROWS:", result["row_count"])

    print("\n" + "=" * 60)
    print("NATURAL LANGUAGE ANSWER:")
    print(result["answer"])

else:
    print("\nERROR:")
    print("Stage:", result.get("stage"))
    print("Message:", result.get("error"))
