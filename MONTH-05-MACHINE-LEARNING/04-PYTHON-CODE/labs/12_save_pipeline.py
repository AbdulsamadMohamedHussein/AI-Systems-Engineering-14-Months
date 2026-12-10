from pathlib import Path
import joblib
from sklearn.datasets import make_classification
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
X,y=make_classification(n_samples=500,n_features=8,random_state=42)
pipe=make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)).fit(X,y)
out=Path(__file__).resolve().parents[1]/"outputs"/"month05_pipeline.joblib"
out.parent.mkdir(parents=True,exist_ok=True)
joblib.dump(pipe,out)
loaded=joblib.load(out)
print("Saved:",out,"Sample:",loaded.predict(X[:5]))