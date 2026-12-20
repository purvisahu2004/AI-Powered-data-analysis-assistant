
from app.rag.llm.sql_generator import generate_sql
from app.sql.validator import validate_sql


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

    if not result["success"]:
        print("GENERATION FAILED:", result)
        continue

    generated_sql = result["generated_sql"]

    validation = validate_sql(generated_sql)

    print("\nGENERATED SQL:")
    print(generated_sql)

    print("\nVALIDATION RESULT:")
    print(validation)

    if validation["valid"]:
        print("\nSTATUS: SQL PASSED VALIDATION")
    else:
        print("\nSTATUS: SQL REJECTED")
