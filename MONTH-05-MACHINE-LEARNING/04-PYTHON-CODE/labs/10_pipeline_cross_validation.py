from sklearn.datasets import make_classification
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold,cross_validate
X,y=make_classification(n_samples=900,n_features=10,random_state=42)
pipe=make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000))
cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
s=cross_validate(pipe,X,y,cv=cv,scoring={"accuracy":"accuracy","f1":"f1","auc":"roc_auc"})
for k in ("test_accuracy","test_f1","test_auc"): print(k,s[k].mean().round(3),s[k].std().round(3))