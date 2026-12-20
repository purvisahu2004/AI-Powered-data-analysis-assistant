

def split_into_chunks(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 150
):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk_size."
        )

    text = text.strip()

    if not text:
        return []

    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # Keep a paragraph together whenever possible.
        if len(paragraph) > chunk_size:

            if current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = ""

            start = 0

            while start < len(paragraph):

                end = min(start + chunk_size, len(paragraph))

                chunk = paragraph[start:end].strip()

                if chunk:
                    chunks.append(chunk)

                if end >= len(paragraph):
                    break

                start = max(start + 1, end - overlap)

            continue

        if not current_chunk:
            current_chunk = paragraph

        elif len(current_chunk) + len(paragraph) + 2 <= chunk_size:
            current_chunk += "\n\n" + paragraph

        else:
            chunks.append(current_chunk.strip())
            current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks
