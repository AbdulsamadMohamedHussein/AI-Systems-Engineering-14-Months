from pathlib import Path
from dataclasses import dataclass

@dataclass
class Document:
    source_id: str
    text: str
    metadata: dict

def load_text_file(path: str) -> Document:
    p = Path(path)
    return Document(p.name, p.read_text(encoding="utf-8"),
                    {"path": str(p), "suffix": p.suffix})

if __name__ == "__main__":
    sample = Path("sample_document.txt")
    if not sample.exists():
        sample.write_text("RAG combines retrieval with language generation.", encoding="utf-8")
    doc = load_text_file(str(sample))
    print(doc.source_id, len(doc.text), doc.metadata)
