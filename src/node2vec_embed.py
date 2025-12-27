import os
import networkx as nx
import pandas as pd
import pickle
from node2vec import Node2Vec

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

graph_path = os.path.join(DATA_DIR, "transaction_graph.pkl")
output_csv = os.path.join(DATA_DIR, "node_embeddings.csv")

# ✅ Load graph using pickle
with open(graph_path, "rb") as f:
    G = pickle.load(f)

node2vec = Node2Vec(
    G,
    dimensions=64,
    walk_length=20,
    num_walks=100,
    workers=2,
    p=1,
    q=2
)

model = node2vec.fit(window=10, min_count=1)

embeddings = [[node] + list(model.wv[node]) for node in G.nodes()]
columns = ["node"] + [f"emb_{i}" for i in range(64)]

df_embed = pd.DataFrame(embeddings, columns=columns)
df_embed.to_csv(output_csv, index=False)

print(f"Node embeddings saved at:\n{output_csv}")
