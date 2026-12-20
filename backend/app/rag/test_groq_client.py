

from app.rag.llm.groq_client import generate_response


prompt = """
Explain what SQL is in simple words.
Give one simple example.
"""


response = generate_response(prompt)

print("\nLLM Response:")
print(response)
