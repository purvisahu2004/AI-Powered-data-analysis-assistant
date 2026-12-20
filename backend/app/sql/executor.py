
from sqlalchemy import text

from app.database.connection import engine
from app.sql.validator import validate_sql


def execute_sql(query: str):

    # Step 1: Validate SQL before execution
    validation_result = validate_sql(query)

    if not validation_result["valid"]:
        return {
            "success": False,
            "stage": "validation",
            "error": validation_result["message"],
            "data": [],
            "row_count": 0
        }

    # Step 2: Execute the validated SQL
    try:
        with engine.connect() as connection:

            result = connection.execute(text(query))
            print("SQL received by executor:", repr(query))
            print("SQL execution result:", result)

            rows = result.mappings().all()

            database_results = [
                dict(row) for row in rows
            ]

            # Debug information
            print("\n========== SQL EXECUTION DEBUG ==========")
            print("Generated SQL:", query)
            print("Returned rows:", len(database_results))
            print("Database results:", database_results)
            print("=========================================\n")

            return {
                "success": True,
                "stage": "execution",
                "data": database_results,
                "row_count": len(database_results)
            }

    except Exception as error:

        print("\n========== SQL EXECUTION ERROR ==========")
        print("Error:", str(error))
        print("=========================================\n")

        return {
            "success": False,
            "stage": "execution",
            "error": str(error),
            "data": [],
            "row_count": 0
        }
