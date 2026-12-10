from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix,precision_score,recall_score,f1_score,roc_auc_score,average_precision_score
X,y=make_classification(n_samples=1500,weights=[.92,.08],random_state=5)
a,b,c,d=train_test_split(X,y,stratify=y,random_state=5)
m=LogisticRegression(max_iter=2000).fit(a,c); prob=m.predict_proba(b)[:,1]
for t in (.3,.5,.7):
 p=(prob>=t).astype(int)
 print("threshold",t,"matrix",confusion_matrix(d,p),"precision",precision_score(d,p,zero_division=0),"recall",recall_score(d,p,zero_division=0),"F1",f1_score(d,p,zero_division=0))
print("ROC-AUC",roc_auc_score(d,prob),"PR-AUC",average_precision_score(d,prob))