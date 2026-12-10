import numpy as np
from sklearn.datasets import make_regression
from sklearn.linear_model import Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
X,y=make_regression(n_samples=700,n_features=20,n_informative=6,noise=20,random_state=7)
a,b,c,d=train_test_split(X,y,random_state=7)
for name,est in [("Ridge",Ridge(alpha=2)),("Lasso",Lasso(alpha=.1,max_iter=10000))]:
 m=make_pipeline(StandardScaler(),est).fit(a,c)
 print(name,"RMSE",np.sqrt(mean_squared_error(d,m.predict(b))))