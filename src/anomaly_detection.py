import os
import pandas as pd
from sklearn.ensemble import IsolationForest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

input_csv = os.path.join(DATA_DIR, "node_embeddings.csv")
output_csv = os.path.join(DATA_DIR, "fraud_scores.csv")

df = pd.read_csv(input_csv)

X = df.drop(columns=["node"])

model = IsolationForest(
    n_estimators=200,
    contamination=0.05,
    random_state=42
)

df["fraud_flag"] = model.fit_predict(X)
df["fraud_flag"] = df["fraud_flag"].map({1: 0, -1: 1})

df.to_csv(output_csv, index=False)

print("Fraud detection completed")
print("Suspicious nodes:", df["fraud_flag"].sum())
print(f"Saved at:\n{output_csv}")
