
from sqlalchemy import text

from app.database.history_connection import HistorySessionLocal


def save_query_history(
    user_question: str,
    generated_sql: str = None,
    answer: str = None,
    status: str = "success",
    error_message: str = None
):
    """
    Save a user's question and its execution result
    into the query_history table.
    """

    db = HistorySessionLocal()

    try:

        insert_query = text("""
            INSERT INTO query_history (
                user_question,
                generated_sql,
                answer,
                status,
                error_message
            )
            VALUES (
                :user_question,
                :generated_sql,
                :answer,
                :status,
                :error_message
            )
        """)

        db.execute(
            insert_query,
            {
                "user_question": user_question,
                "generated_sql": generated_sql,
                "answer": answer,
                "status": status,
                "error_message": error_message
            }
        )

        db.commit()

        return {
            "success": True,
            "message": "Query history saved successfully."
        }

    except Exception as error:

        db.rollback()

        return {
            "success": False,
            "message": str(error)
        }

    finally:
        db.close()


def get_query_history(limit: int = 20):
    """Retrieve the most recent query history records."""

    db = HistorySessionLocal()

    try:
        result = db.execute(
            text("""
                SELECT
                    id,
                    user_question,
                    generated_sql,
                    answer,
                    status,
                    error_message,
                    created_at
                FROM query_history
                ORDER BY created_at DESC
                LIMIT :limit
            """),
            {"limit": limit}
        )

        return [dict(row) for row in result.mappings().all()]

    finally:
        db.close()


def get_query_suggestions(search_text: str, limit: int = 5):
    """Find previously successful questions matching the search text."""

    if not search_text or len(search_text.strip()) < 2:
        return []

    db = HistorySessionLocal()

    try:
        result = db.execute(
            text("""
                SELECT
                    user_question,
                    MAX(created_at) AS last_used
                FROM query_history
                WHERE user_question LIKE :search_text
                  AND status = 'success'
                GROUP BY user_question
                ORDER BY last_used DESC
                LIMIT :limit
            """),
            {
                "search_text": f"%{search_text.strip()}%",
                "limit": limit
            }
        )

        return [
            row["user_question"]
            for row in result.mappings().all()
        ]

    finally:
        db.close()
