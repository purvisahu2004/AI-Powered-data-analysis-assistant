
from app.rag.vector_store import build_vector_store


collection = build_vector_store()

print("\nChromaDB verification:")
print("Collection name:", collection.name)
print("Total stored records:", collection.count())

# Display one stored record
result = collection.get(
    limit=1,
    include=["documents", "metadatas"]
)

print("\nSample stored document:")
print(result["documents"][0])

print("\nMetadata:")
print(result["metadatas"][0])
