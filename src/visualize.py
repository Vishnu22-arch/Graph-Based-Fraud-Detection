import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

input_csv = os.path.join(DATA_DIR, "fraud_scores.csv")

df = pd.read_csv(input_csv)

X = df.drop(columns=["node", "fraud_flag"])
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

plt.figure(figsize=(8, 6))
plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=df["fraud_flag"],
    cmap="coolwarm",
    alpha=0.7
)
plt.title("Fraud Detection using Node2Vec Embeddings")
plt.xlabel("PCA-1")
plt.ylabel("PCA-2")
plt.colorbar(label="Fraud Flag")
plt.show()
