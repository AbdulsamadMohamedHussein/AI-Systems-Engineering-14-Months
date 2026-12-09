"""Provider-neutral RAG skeleton. Implement each TODO during the course."""
from dataclasses import dataclass
from typing import List

@dataclass
class RetrievedChunk:
    chunk_id: str
    text: str
    source: str
    score: float

def retrieve(query: str, top_k: int = 5) -> List[RetrievedChunk]:
    raise NotImplementedError("Connect and test a retriever")

def build_context(chunks: List[RetrievedChunk]) -> str:
    return "\n\n".join(
        f"[SOURCE: {c.source} | CHUNK: {c.chunk_id}]\n{c.text}"
        for c in chunks
    )

def generate_grounded_answer(query: str, context: str) -> str:
    raise NotImplementedError("Connect a model with a versioned prompt")

def answer_question(query: str) -> str:
    chunks = retrieve(query)
    if not chunks:
        return "I could not find supporting information in the available sources."
    return generate_grounded_answer(query, build_context(chunks))

if __name__ == "__main__":
    print("RAG skeleton ready. Configure a retriever and generator.")
