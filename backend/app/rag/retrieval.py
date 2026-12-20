
from sentence_transformers import SentenceTransformer

from app.rag.vector_store import (
    CHROMA_DIR,
    COLLECTION_NAME
)

import chromadb


# Load the embedding model
model = SentenceTransformer("BAAI/bge-small-en-v1.5")


# Connect to persistent ChromaDB
client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

collection = client.get_collection(
    name=COLLECTION_NAME
)


def retrieve_relevant_documents(
    question: str,
    top_k: int = 3
):
    """
    Retrieve the most relevant knowledge chunks
    for a user's question.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Convert the user question into an embedding
    query_embedding = model.encode(
        "Represent this sentence for searching relevant passages: "
        + question.strip(),
        normalize_embeddings=True
    ).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_documents = []

    for index in range(len(results["documents"][0])):

        retrieved_documents.append({
            "content": results["documents"][0][index],
            "metadata": results["metadatas"][0][index],
            "distance": results["distances"][0][index]
        })

    return retrieved_documents
