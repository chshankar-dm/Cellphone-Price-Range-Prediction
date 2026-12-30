from pathlib import Path
import joblib
import pandas as pd
import sklearn
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
csv_path = ROOT / "Data" / "datasets_11167_15520_train.csv"
df = pd.read_csv(csv_path)

target = "price_range"
features = [c for c in df.columns if c != target]
X = df[features].copy()
y = df[target].astype(int)

# The notebook identifies zero screen width and zero pixel height as impossible values.
for col in ["sc_w", "px_height"]:
    X.loc[X[col] == 0, col] = pd.NA

pipeline = Pipeline([
    ("impute", SimpleImputer(strategy="median")),
    ("scale", StandardScaler()),
    ("model", LogisticRegression(C=100, max_iter=10000, random_state=42)),
])
pipeline.fit(X, y)

labels = ["Low", "Medium", "High", "Very High"]
bundle = {
    "pipeline": pipeline,
    "features": features,
    "labels": labels,
    "defaults": X.median().to_dict(),
    "sklearn_version": sklearn.__version__,
}
joblib.dump(bundle, ROOT / "mobile_price_model.joblib")
print(f"Saved model to {ROOT / 'mobile_price_model.joblib'}")
print(f"Training rows: {len(X)} | Features: {len(features)} | scikit-learn: {sklearn.__version__}")
