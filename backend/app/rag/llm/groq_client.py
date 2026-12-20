
import os

from dotenv import load_dotenv
from groq import Groq


# Load environment variables from the project root
load_dotenv()


# Read API key securely
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. "
        "Please configure it in your .env file."
    )


# Initialize Groq client
client = Groq(
    api_key=GROQ_API_KEY
)


def generate_response(prompt: str) -> str:
    """
    Send a prompt to Groq and return the LLM response.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=500
    )

    return response.choices[0].message.content
