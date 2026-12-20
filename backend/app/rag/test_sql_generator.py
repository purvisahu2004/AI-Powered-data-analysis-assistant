
from app.rag.llm.sql_generator import generate_sql


questions = [
    "What are the top 5 selling products?",
    "Calculate the total revenue from completed orders.",
    "How many customers are there in each city?",
    "Which payment methods are used by customers?"
]


for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    result = generate_sql(question)

    if result["success"]:

        print("\nGENERATED SQL:")
        print(result["generated_sql"])

        print("\nRETRIEVED SOURCES:")
        for source in result["retrieved_sources"]:
            print("-", source)

    else:

        print("\nERROR:")
        print(result)

    print("\nRETRIEVED SOURCE CHUNKS:")

print("Available response keys:", result.keys())

for index, chunk in enumerate(result["retrieved_chunks"], start=1):
    print(f"\nCHUNK {index}")
    print("Source:", chunk["source"])
    print("Category:", chunk["category"])
    print("Distance:", chunk["distance"])
    print("Content:")
    print(chunk["content"])