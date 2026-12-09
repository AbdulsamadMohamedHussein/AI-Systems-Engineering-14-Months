"""Reciprocal Rank Fusion demonstration."""

def reciprocal_rank_fusion(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)

if __name__ == "__main__":
    dense = ["doc2", "doc1", "doc3"]
    lexical = ["doc1", "doc4", "doc2"]
    print(reciprocal_rank_fusion([dense, lexical]))
