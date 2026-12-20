
from app.rag.document_loader import load_documents
from app.rag.chunker import split_into_chunks


documents = load_documents()

print("Total documents loaded:", len(documents))

for document in documents:

    chunks = split_into_chunks(document["content"])

    print("\nDocument:", document["metadata"]["source"])
    print("Category:", document["metadata"]["category"])
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {index}:")
        print(chunk[:150])
