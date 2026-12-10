from sklearn.datasets import make_classification
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
X,_=make_classification(n_samples=500,n_features=12,n_informative=7,random_state=42)
Z=StandardScaler().fit_transform(X)
p=PCA(n_components=2).fit(Z)
print("Explained variance:",p.explained_variance_ratio_)
print("Total:",p.explained_variance_ratio_.sum())
print("Reduced shape:",p.transform(Z).shape)