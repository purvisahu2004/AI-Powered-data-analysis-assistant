
from app.rag.llm.sql_generator import generate_sql
from app.rag.llm.answer_generator import generate_natural_language_answer

from app.sql.validator import validate_sql
from app.sql.executor import execute_sql

from app.services.history_service import save_query_history


def answer_database_question(question: str):
    """
    Complete Text-to-SQL workflow:

    Question
        -> RAG Retrieval
        -> SQL Generation
        -> SQL Validation
        -> MySQL Execution
        -> Natural Language Answer
        -> Save Query History
    """

    # Step 1: Generate SQL using RAG + LLM
    generation_result = generate_sql(question)

    if not generation_result["success"]:

        save_query_history(
            user_question=question,
            status="failed",
            error_message=generation_result.get("error")
        )

        return generation_result

    generated_sql = generation_result["generated_sql"]

    # Step 2: Validate generated SQL
    validation_result = validate_sql(generated_sql)

    if not validation_result["valid"]:

        save_query_history(
            user_question=question,
            generated_sql=generated_sql,
            status="failed",
            error_message=validation_result["message"]
        )

        return {
            "success": False,
            "stage": "validation",
            "generated_sql": generated_sql,
            "error": validation_result["message"]
        }

    # Step 3: Execute SQL against MySQL
    execution_result = execute_sql(generated_sql)

    if not execution_result["success"]:

        save_query_history(
            user_question=question,
            generated_sql=generated_sql,
            status="failed",
            error_message=execution_result["error"]
        )

        return {
            "success": False,
            "stage": "execution",
            "generated_sql": generated_sql,
            "error": execution_result["error"]
        }

    query_results = execution_result["data"]

    # Step 4: Generate natural-language answer
    try:
        natural_language_answer = generate_natural_language_answer(
            question=question,
            sql_query=generated_sql,
            query_results=query_results
        )

    except Exception as error:

        save_query_history(
            user_question=question,
            generated_sql=generated_sql,
            status="failed",
            error_message=str(error)
        )

        return {
            "success": False,
            "stage": "answer_generation",
            "generated_sql": generated_sql,
            "error": str(error)
        }

    # Step 5: Save successful query history
    history_result = save_query_history(
        user_question=question,
        generated_sql=generated_sql,
        answer=natural_language_answer,
        status="success"
    )

    # Step 6: Return complete response
    return {
        "success": True,
        "question": question,
        "generated_sql": generated_sql,
        "retrieved_sources": generation_result["retrieved_sources"],
        "retrieved_chunks": generation_result["retrieved_chunks"],
        "data": query_results,
        "row_count": execution_result["row_count"],
        "answer": natural_language_answer,
        "history_saved": history_result["success"]
    }

