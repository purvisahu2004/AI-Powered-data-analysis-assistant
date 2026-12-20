
def build_sql_prompt(question: str, retrieved_documents: list) -> str:
    """
    Build a structured prompt for MySQL Text-to-SQL generation.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    context_parts = []

    for index, document in enumerate(retrieved_documents, start=1):

        source = document["metadata"]["source"]
        content = document["content"]

        context_parts.append(
            f"""
Knowledge Document {index}
Source: {source}

Content:
{content}
"""
        )

    retrieved_context = "\n".join(context_parts)

    prompt = f"""
You are an expert MySQL Text-to-SQL assistant.

Your task is to convert business questions into
correct MySQL SELECT queries using the supplied
database knowledge.

DATABASE KNOWLEDGE:
{retrieved_context}

SQL GENERATION INSTRUCTIONS:

1. Generate only valid MySQL SELECT statements.

2. Use only documented tables and columns.

3. You may combine information from multiple
   knowledge documents to answer a question.

4. You may use:
   - INNER JOIN
   - LEFT JOIN
   - RIGHT JOIN
   - GROUP BY
   - HAVING
   - ORDER BY
   - LIMIT
   - COUNT, SUM, AVG, MIN, MAX
   - Subqueries
   - EXISTS and NOT EXISTS
   - CASE expressions

5. Use the exact documented foreign-key relationships
   when generating JOIN conditions.

6. Verify every table and column against the supplied
   knowledge before generating SQL.

7. Never assume that a column is named "id".
   Use the documented primary and foreign keys.

8. For historical sales calculations, use
   order_items.unit_price rather than products.price.

9. Exclude cancelled orders when calculating
   completed-order revenue or sales.

10. Use successful payments when calculating
    collected revenue.

11. Do not confuse completed-order revenue with
    collected revenue.

12. Do not invent tables, columns, relationships,
    database records or business definitions.

REASONING AND ABSTENTION RULES:

13. A question does not need to appear as an exact
    example in the knowledge documents.

14. Determine whether the requested information can
    be derived from the documented tables, columns,
    relationships and business rules.

15. Use appropriate SQL operations to derive answers.
    For example, a question about customers who never
    placed orders can be answered using NOT EXISTS
    if the customer-order relationship is documented.

16. Do not abstain merely because a question requires
    JOINs, aggregations, filtering or subqueries.

17. Return INSUFFICIENT_CONTEXT only when essential
    schema information, relationships or business
    definitions required to construct the query
    are genuinely missing.

18. If the question is unrelated to the documented
    business database, return INSUFFICIENT_CONTEXT.

SAFETY RULES:

19. Never generate INSERT, UPDATE, DELETE, DROP,
    ALTER, CREATE, TRUNCATE or other write operations.

20. Generate exactly one SQL statement.

21. Never generate multiple SQL statements.

USER QUESTION:
{question}

OUTPUT REQUIREMENTS:

Return only one MySQL SELECT query.

If essential database knowledge is genuinely missing,
return exactly:
INSUFFICIENT_CONTEXT

Do not include Markdown code fences.
Do not include explanations.
Do not include additional text.
"""

    return prompt
