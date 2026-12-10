from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV,train_test_split
from sklearn.metrics import classification_report
X,y=make_classification(n_samples=1000,n_features=12,random_state=42)
a,b,c,d=train_test_split(X,y,stratify=y,random_state=42)
search=RandomizedSearchCV(RandomForestClassifier(random_state=42),
 {"n_estimators":[100,200,300],"max_depth":[None,4,8,12],"min_samples_leaf":[1,2,4]},
 n_iter=10,cv=5,scoring="f1",random_state=42,n_jobs=-1)
search.fit(a,c)
print("Best:",search.best_params_,"CV F1:",search.best_score_)
print(classification_report(d,search.best_estimator_.predict(b)))