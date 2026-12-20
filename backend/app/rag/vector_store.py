
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

from app.rag.document_loader import load_documents
from app.rag.chunker import split_into_chunks


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]
CHROMA_DIR = PROJECT_ROOT / "chroma_db"

# ChromaDB configuration
COLLECTION_NAME = "business_knowledge"
EMBEDDING_MODEL_NAME = "BAAI/bge-small-en-v1.5"


def build_vector_store():

    print("Loading knowledge documents...")

    documents = load_documents()

    all_chunks = []
    all_ids = []
    all_metadata = []

    # Split documents into chunks
    for document in documents:

        chunks = split_into_chunks(document["content"])

        for index, chunk in enumerate(chunks):

            chunk_id = (
                document["metadata"]["file_path"]
                .replace("\\", "/")
                .replace("/", "__")
                + f"__chunk_{index}"
            )

            all_chunks.append(chunk)
            all_ids.append(chunk_id)

            all_metadata.append({
                **document["metadata"],
                "chunk_index": index
            })

    if not all_chunks:
        raise ValueError("No chunks available to index.")

    print("Total chunks:", len(all_chunks))

    # Load embedding model
    print("Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    # Convert text chunks into numerical vectors
    print("Generating embeddings...")

    embeddings = model.encode(
        all_chunks,
        normalize_embeddings=True,
        show_progress_bar=True
    ).tolist()

    # Create persistent ChromaDB client
    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    # Create or access collection
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    # Store chunks and embeddings
    collection.upsert(
        ids=all_ids,
        documents=all_chunks,
        metadatas=all_metadata,
        embeddings=embeddings
    )

    print("\nKnowledge base successfully indexed!")
    print("Stored chunks:", collection.count())
    print("Database location:", CHROMA_DIR)

    return collection
