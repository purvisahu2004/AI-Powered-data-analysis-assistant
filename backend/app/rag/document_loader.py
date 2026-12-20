
from pathlib import Path


# Locate the project root automatically
PROJECT_ROOT = Path(__file__).resolve().parents[3]

KNOWLEDGE_DIR = PROJECT_ROOT / "data" / "knowledge"


def load_documents():

    documents = []

    if not KNOWLEDGE_DIR.exists():
        raise FileNotFoundError(
            f"Knowledge directory not found: {KNOWLEDGE_DIR}"
        )

    # Find all Markdown files recursively
    files = list(KNOWLEDGE_DIR.rglob("*.md"))

    if not files:
        raise FileNotFoundError(
            f"No Markdown documents found in {KNOWLEDGE_DIR}"
        )

    for file_path in files:

        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            continue

        # Store document content and metadata
        documents.append({
            "content": content,
            "metadata": {
                "source": file_path.name,
                "category": file_path.parent.name,
                "file_path": str(file_path.relative_to(PROJECT_ROOT))
            }
        })

    return documents
