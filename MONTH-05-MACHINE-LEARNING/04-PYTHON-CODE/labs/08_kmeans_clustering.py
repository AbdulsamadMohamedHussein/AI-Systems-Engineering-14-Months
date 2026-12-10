from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
X,_=make_blobs(n_samples=600,centers=4,cluster_std=1.4,random_state=42)
X=StandardScaler().fit_transform(X)
for k in (2,3,4,5,6):
 m=KMeans(n_clusters=k,n_init=10,random_state=42)
 labels=m.fit_predict(X)
 print("k",k,"inertia",round(m.inertia_,2),"silhouette",round(silhouette_score(X,labels),3))