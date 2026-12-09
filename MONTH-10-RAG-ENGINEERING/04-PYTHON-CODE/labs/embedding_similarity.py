"""Cosine similarity lab. Requires NumPy."""
import numpy as np

def cosine_similarity(a, b):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if a.ndim != 1 or b.ndim != 1 or a.shape != b.shape:
        raise ValueError("Expected same-size one-dimensional vectors")
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")
    return float(np.dot(a, b) / denom)

if __name__ == "__main__":
    print(cosine_similarity([1, 0, 1], [0.8, 0.1, 0.9]))
