
def split_into_chunks(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 150
):
    """
    Split text into meaningful chunks while preserving
    paragraph boundaries and avoiding word-level cuts.

    Long paragraphs are split using word boundaries.
    Overlap is maintained between chunks of long paragraphs.
    """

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

    def split_long_paragraph(paragraph):
        """Split a long paragraph without cutting normal words."""

        words = paragraph.split()
        paragraph_chunks = []

        start = 0

        while start < len(words):

            chunk_words = []
            current_length = 0
            end = start

            while end < len(words):

                word = words[end]

                additional_length = (
                    len(word) if not chunk_words
                    else len(word) + 1
                )

                if current_length + additional_length > chunk_size:
                    break

                chunk_words.append(word)
                current_length += additional_length
                end += 1

            # Handle an exceptionally long individual token.
            if not chunk_words:
                word = words[start]
                paragraph_chunks.append(word[:chunk_size])

                if len(word) > chunk_size:
                    words[start] = word[chunk_size:]
                else:
                    start += 1

                continue

            paragraph_chunks.append(" ".join(chunk_words))

            if end >= len(words):
                break

            # Calculate overlap using complete words.
            overlap_words = []
            overlap_length = 0

            for word in reversed(chunk_words):

                additional_length = (
                    len(word) if not overlap_words
                    else len(word) + 1
                )

                if overlap_length + additional_length > overlap:
                    break

                overlap_words.insert(0, word)
                overlap_length += additional_length

            start = end - len(overlap_words)

            # Ensure forward progress.
            if start <= end - len(chunk_words):
                start = end

        return paragraph_chunks

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # Split only paragraphs exceeding the chunk size.
        if len(paragraph) > chunk_size:

            if current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = ""

            chunks.extend(
                split_long_paragraph(paragraph)
            )

            continue

        # Keep smaller paragraphs together.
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
