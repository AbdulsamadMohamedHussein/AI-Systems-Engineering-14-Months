from sklearn.datasets import make_classification
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
X,y=make_classification(n_samples=1200,n_features=12,random_state=21)
a,b,c,d=train_test_split(X,y,stratify=y,random_state=21)
for name,m in [("Tree",DecisionTreeClassifier(max_depth=4,random_state=21)),("Forest",RandomForestClassifier(n_estimators=150,random_state=21))]:
 m.fit(a,c); p=m.predict(b)
 print(name,"accuracy",accuracy_score(d,p),"F1",f1_score(d,p))