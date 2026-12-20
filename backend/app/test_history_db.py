from sqlalchemy import text

from app.database.history_connection import history_engine


try:

    with history_engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM query_history")
        )

        total_records = result.scalar()

        print("History database connection successful!")
        print("Total history records:", total_records)

except Exception as error:

    print("History database connection failed!")
    print("Error:", error)