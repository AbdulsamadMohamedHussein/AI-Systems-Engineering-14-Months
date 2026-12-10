from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
X, y = make_classification(n_samples=1000, weights=[0.8, 0.2], random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
print("Train/test:", Xtr.shape, Xte.shape)
print("Positive rates:", ytr.mean(), yte.mean())