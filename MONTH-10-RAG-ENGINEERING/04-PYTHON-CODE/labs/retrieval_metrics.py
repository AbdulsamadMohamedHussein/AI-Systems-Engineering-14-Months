def precision_at_k(relevance, k):
    if k <= 0:
        raise ValueError("k must be positive")
    return sum(bool(x) for x in relevance[:k]) / k

def recall_at_k(relevance, total_relevant, k):
    if total_relevant <= 0:
        return 0.0
    return sum(bool(x) for x in relevance[:k]) / total_relevant

def reciprocal_rank(relevance):
    for rank, relevant in enumerate(relevance, start=1):
        if relevant:
            return 1.0 / rank
    return 0.0

if __name__ == "__main__":
    labels = [0, 1, 1, 0, 1]
    print("P@3:", precision_at_k(labels, 3))
    print("R@3:", recall_at_k(labels, 3, 3))
    print("RR:", reciprocal_rank(labels))
