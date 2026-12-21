
import chromadb

from sentence_transformers import (
    SentenceTransformer,
    CrossEncoder
)

# Relative import works whether the application
# is imported as app.rag or backend.app.rag.
from .vector_store import (
    CHROMA_DIR,
    COLLECTION_NAME
)


# ==========================================
# 1. LOAD EMBEDDING MODEL
# ==========================================

EMBEDDING_MODEL_NAME = "BAAI/bge-small-en-v1.5"

print("Loading embedding model...")

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL_NAME
)


# ==========================================
# 2. LOAD CROSS-ENCODER RERANKER
# ==========================================

RERANKER_MODEL_NAME = "BAAI/bge-reranker-v2-m3"

print("Loading cross-encoder reranker...")

reranker = CrossEncoder(
    RERANKER_MODEL_NAME,
    max_length=512
)


# ==========================================
# 3. CONNECT TO CHROMADB
# ==========================================

client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

collection = client.get_collection(
    name=COLLECTION_NAME
)


# ==========================================
# 4. RETRIEVE CANDIDATE DOCUMENTS
# ==========================================

def retrieve_candidate_documents(
    question: str,
    candidate_k: int = 20
):
    """
    Retrieve candidate chunks using BGE embeddings.

    These candidates will be passed to the
    cross-encoder for reranking.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if candidate_k <= 0:
        raise ValueError(
            "candidate_k must be greater than zero."
        )

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    query_embedding = embedding_model.encode(
        "Represent this sentence for searching relevant passages: "
        + question.strip(),
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(candidate_k, total_chunks),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    candidate_documents = []

    for index in range(len(results["documents"][0])):

        candidate_documents.append({
            "content": results["documents"][0][index],
            "metadata": results["metadatas"][0][index],
            "distance": results["distances"][0][index]
        })

    return candidate_documents


# ==========================================
# 5. RERANK CANDIDATE DOCUMENTS
# ==========================================

def rerank_documents(
    question: str,
    candidate_documents: list,
    top_k: int = 3
):
    """
    Rerank candidate chunks using a cross-encoder.

    The cross-encoder evaluates the question and
    each chunk together and assigns a relevance score.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError(
            "top_k must be greater than zero."
        )

    if not candidate_documents:
        return []

    # Create question-document pairs.
    pairs = [
        (
            question.strip(),
            document["content"]
        )
        for document in candidate_documents
    ]

    # Calculate cross-encoder relevance scores.
    scores = reranker.predict(
        pairs,
        show_progress_bar=False
    )

    # Attach scores to their respective documents.
    reranked_documents = []

    for document, score in zip(
        candidate_documents,
        scores
    ):

        reranked_documents.append({
            **document,
            "reranker_score": float(score)
        })

    # Sort by cross-encoder score, highest first.
    reranked_documents.sort(
        key=lambda document: document["reranker_score"],
        reverse=True
    )

    return reranked_documents[:top_k]


# ==========================================
# 6. COMPLETE RETRIEVAL PIPELINE
# ==========================================

def retrieve_relevant_documents(
    question: str,
    top_k: int = 3,
    candidate_k: int = 20
):
    """
    Complete two-stage retrieval pipeline:

    1. Retrieve candidate chunks using BGE embeddings.
    2. Rerank candidates using the cross-encoder.
    3. Return the highest-ranked chunks.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError(
            "top_k must be greater than zero."
        )

    if candidate_k <= 0:
        raise ValueError(
            "candidate_k must be greater than zero."
        )

    # Stage 1: Semantic retrieval.
    candidates = retrieve_candidate_documents(
        question=question,
        candidate_k=candidate_k
    )

    # Stage 2: Cross-encoder reranking.
    final_documents = rerank_documents(
        question=question,
        candidate_documents=candidates,
        top_k=top_k
    )

    return final_documents
