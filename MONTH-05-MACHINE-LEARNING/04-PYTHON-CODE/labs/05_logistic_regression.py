from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix
X,y=make_classification(n_samples=1000,n_features=10,weights=[.7,.3],random_state=42)
a,b,c,d=train_test_split(X,y,stratify=y,random_state=42)
m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)).fit(a,c)
print(confusion_matrix(d,m.predict(b)))
print(classification_report(d,m.predict(b),zero_division=0))