
from app.rag.chunker import split_into_chunks

sample_text = """
Customers can place multiple orders in the database.

Each order can contain multiple products. Historical product
prices are stored in the order_items table.

The unit_price column represents the historical price per unit
at the time of purchase. It should be used when calculating
revenue from past orders.
"""

chunks = split_into_chunks(
    sample_text,
    chunk_size=120,
    overlap=30
)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")
    print(chunk)
    print("Length:", len(chunk))
