import os
import pandas as pd
import networkx as nx
import pickle

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

input_csv = os.path.join(DATA_DIR, "transactions.csv")
output_graph = os.path.join(DATA_DIR, "transaction_graph.pkl")

df = pd.read_csv(input_csv)

G = nx.DiGraph()

for _, row in df.iterrows():
    s, r, amt = row["sender"], row["receiver"], row["amount"]
    if G.has_edge(s, r):
        G[s][r]["weight"] += amt
    else:
        G.add_edge(s, r, weight=amt)

print("Graph built successfully")
print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())

# ✅ Save using pickle (NetworkX compatible)
with open(output_graph, "wb") as f:
    pickle.dump(G, f)

print(f"Graph saved at:\n{output_graph}")
