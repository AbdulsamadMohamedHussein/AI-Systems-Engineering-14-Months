import numpy as np
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
X, y = make_regression(n_samples=800, n_features=6, noise=18, random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, random_state=42)
m = LinearRegression().fit(Xtr, ytr)
p = m.predict(Xte)
print("MAE", mean_absolute_error(yte,p), "RMSE", np.sqrt(mean_squared_error(yte,p)), "R2", r2_score(yte,p))