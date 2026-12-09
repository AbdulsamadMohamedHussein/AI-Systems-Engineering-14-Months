def chunk_text(text: str, max_chars: int = 700, overlap: int = 100):
    if max_chars <= 0 or overlap < 0 or overlap >= max_chars:
        raise ValueError("Require max_chars > overlap >= 0")
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap
    return chunks

if __name__ == "__main__":
    sample = "RAG engineering studies ingestion, chunking, embeddings and retrieval. " * 20
    for i, chunk in enumerate(chunk_text(sample), 1):
        print(i, len(chunk), chunk[:60])
