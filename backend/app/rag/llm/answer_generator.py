
import json

from app.rag.llm.groq_client import generate_response


def generate_natural_language_answer(
    question: str,
    sql_query: str,
    query_results: list
):

    # Handle empty results as a valid database outcome
    if not query_results:

        prompt = f"""
You are a helpful business data analyst assistant.

The user's SQL query was successfully executed
against the database, but it returned ZERO records.

USER QUESTION:
{question}

EXECUTED SQL:
{sql_query}

IMPORTANT INSTRUCTIONS:

1. The database query executed successfully.
2. Zero records is a valid and meaningful result.
3. Do NOT say that database knowledge is insufficient.
4. Do NOT say that you cannot answer the question.
5. Clearly explain that no records matched the
   requested condition.
6. Interpret the user's actual question and SQL condition
   to provide a natural, sensible response.
7. Do not invent database records or numbers.
8. Do not generate another SQL query.

Examples:

Question: Which customers have never placed an order?
Answer: There are no customers who have never placed
an order in the available database. All customers
have placed at least one order.

Question: Which products have never been ordered?
Answer: There are no products that have never been
ordered in the available database. All products
have appeared in at least one order.

Question: Which orders are cancelled?
Answer: There are no cancelled orders in the available
database.

Question: Which products have less than 10 units in stock?
Answer: No products currently have less than 10 units
in stock.

These are examples of response style only.
Always interpret the actual user question.

Return only the final answer in natural language.
"""

        response = generate_response(prompt)
        return response.strip()

    # Handle queries that return actual database records
    formatted_results = json.dumps(
        query_results,
        indent=2,
        default=str
    )

    prompt = f"""
You are a careful business data analyst assistant.

Answer the user's question using ONLY the actual
database results provided below.

USER QUESTION:
{question}

EXECUTED SQL:
{sql_query}

ACTUAL DATABASE RESULTS:
{formatted_results}

STRICT RULES:

1. Use only the information in the database results.
2. Never invent names, numbers, dates or facts.
3. Explain the results clearly and naturally.
4. Include relevant numbers and names from the results.
5. Do not claim that information is missing when
   the results contain sufficient information.
6. Do not generate another SQL query.
7. Do not add unsupported explanations.

Return only the final answer in natural language.
"""

    response = generate_response(prompt)

    return response.strip()
