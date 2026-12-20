

import json

from app.rag.llm.groq_client import generate_response


ABSTENTION_MESSAGE = (
    "I'm sorry, but I don't have enough information "
    "in the available database to answer this question."
)


def generate_natural_language_answer(
    question: str,
    sql_query: str,
    query_results: list
):

    # Case 1: No matching database records
    if not query_results:
        return (
            "I couldn't find any matching records "
            "in the available database for your question."
        )

    formatted_results = json.dumps(
        query_results,
        indent=2,
        default=str
    )

    prompt = f"""
You are a careful business data analyst assistant.

Your responsibility is to answer questions using
ONLY the actual database results provided below.

USER QUESTION:
{question}

EXECUTED SQL:
{sql_query}

ACTUAL DATABASE RESULTS:
{formatted_results}

STRICT ANSWERING RULES:

1. Use only the information present in the database results.

2. Never invent names, numbers, dates, facts,
   explanations, or assumptions.

3. Never use general knowledge to fill missing
   database information.

4. Do not assume that missing information is true.

5. If the results do not contain enough information
   to answer the user's actual question, respond:

   "{ABSTENTION_MESSAGE}"

6. If the results contain relevant information,
   answer clearly and accurately.

7. Do not add claims that cannot be verified
   from the database results.

8. If the query returns no records, explain that
   no matching records were found.

9. Do not generate another SQL query.

10. If uncertain, abstain instead of guessing.

Return only the final answer in natural language.
"""

    response = generate_response(prompt)

    return response.strip()
