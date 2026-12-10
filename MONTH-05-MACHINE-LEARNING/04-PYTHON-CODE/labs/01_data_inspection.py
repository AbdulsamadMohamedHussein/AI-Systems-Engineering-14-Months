import pandas as pd
from sklearn.datasets import make_classification
X, y = make_classification(n_samples=500, n_features=8, n_informative=5, random_state=42)
df = pd.DataFrame(X, columns=[f"feature_{i}" for i in range(X.shape[1])])
df["target"] = y
print(df.head(), "\nShape:", df.shape, "\nMissing:\n", df.isna().sum())
print("\nTarget counts:\n", df.target.value_counts())
print("\nSummary:\n", df.describe().T)