# Graph-Based Fraud Detection

A machine learning project that applies graph representation learning with unsupervised anomaly detection to identify fraudulent users in transaction networks.

## Overview

This project implements an end-to-end fraud detection pipeline that:
1. Generates synthetic transaction data
2. Constructs a transaction graph from the data
3. Generates node embeddings using Node2Vec
4. Detects anomalies using Isolation Forest
5. Visualizes the results using PCA

## Why Graph-Based Fraud Detection?

Traditional tabular fraud detection methods fail to capture complex relationships between users. In real-world financial systems:

- Fraud labels are scarce or delayed
- Fraudsters exploit network structure rather than isolated features
- Transaction behavior is relational, not independent

By modeling transactions as a graph:
- Users become nodes
- Transactions become weighted, directed edges
- Structural and behavioral patterns emerge naturally

Node2Vec embeddings capture these patterns, while Isolation Forest enables fraud detection without requiring labeled data.

## Project Structure

```
Graph-Based Fraud Detection/
├── data/                      # Data directory
│   ├── transactions.csv       # Generated transaction data
│   ├── transaction_graph.pkl  # NetworkX graph object
│   ├── node_embeddings.csv    # Node2Vec embeddings
│   └── fraud_scores.csv       # Fraud detection results
├── src/                       # Source code
│   ├── generate_data.py       # Generate synthetic transaction data
│   ├── build_graph.py         # Build transaction graph
│   ├── node2vec_embed.py      # Generate node embeddings
│   ├── anomaly_detection.py   # Detect fraudulent nodes
│   └── visualize.py           # Visualize results
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Features

- **Synthetic Data Generation**: Creates realistic transaction datasets with embedded fraud patterns
- **Graph Construction**: Builds weighted directed graphs from transaction data
- **Node Embeddings**: Uses Node2Vec to learn low-dimensional representations of nodes
- **Anomaly Detection**: Employs Isolation Forest algorithm to identify suspicious nodes
- **Visualization**: Provides PCA-based visualization of fraud detection results

## Requirements

- Python 3.11.9
- pandas
- networkx
- node2vec
- scikit-learn
- matplotlib

## Installation

1. Clone or download this repository

2. Create a virtual environment (recommended):
```bash
python -m venv fraud_env
```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     fraud_env\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source fraud_env/bin/activate
     ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the pipeline in the following order:

### Step 1: Generate Transaction Data
```bash
python src/generate_data.py
```
This script generates synthetic transaction data with embedded fraud patterns and saves it to `data/transactions.csv`.

### Step 2: Build Transaction Graph
```bash
python src/build_graph.py
```
This script constructs a weighted directed graph from the transaction data and saves it to `data/transaction_graph.pkl`.

### Step 3: Generate Node Embeddings
```bash
python src/node2vec_embed.py
```
This script uses Node2Vec to generate 64-dimensional embeddings for each node and saves them to `data/node_embeddings.csv`.

### Step 4: Detect Fraudulent Nodes
```bash
python src/anomaly_detection.py
```
This script applies Isolation Forest to detect anomalous nodes and saves the results to `data/fraud_scores.csv`.

### Step 5: Visualize Results
```bash
python src/visualize.py
```
This script creates a PCA-based visualization of the fraud detection results.

## How It Works

### 1. Data Generation
The `generate_data.py` script creates synthetic transaction data with:
- 200 users
- 3000 normal transactions
- 200 fraudulent transactions (5 fraud users, 40 transactions each)
- Fraudulent transactions have higher amounts (5000-20000) compared to normal transactions

### 2. Graph Construction
The `build_graph.py` script:
- Reads transaction data from CSV
- Constructs a directed graph where nodes represent users
- Edges represent transactions with weights equal to transaction amounts
- Aggregates multiple transactions between the same users

### 3. Node Embeddings
The `node2vec_embed.py` script:
- Uses Node2Vec algorithm to learn node representations
- Parameters:
  - `dimensions=64`: Embedding dimension
  - `walk_length=20`: Length of random walks
  - `num_walks=100`: Number of walks per node
  - `p=1, q=2`: Return and in-out parameters

### 4. Anomaly Detection
The `anomaly_detection.py` script:
- Uses Isolation Forest with:
  - `n_estimators=200`: Number of trees
  - `contamination=0.05`: Expected proportion of outliers
- Flags nodes as fraudulent (1) or normal (0)

### 5. Visualization
The `visualize.py` script:
- Reduces embeddings to 2D using PCA
- Creates a scatter plot colored by fraud flag
- Helps visualize the separation between normal and fraudulent nodes

## Output Files

- **transactions.csv**: Generated transaction data with columns: `sender`, `receiver`, `amount`
- **transaction_graph.pkl**: Pickled NetworkX graph object
- **node_embeddings.csv**: Node embeddings with 64 dimensions
- **fraud_scores.csv**: Fraud detection results with `fraud_flag` column (0=normal, 1=fraudulent)

## Key Results and Observations

- Approximately 5% of users were flagged as anomalous
- Fraudulent users appeared as outliers in the embedding space
- Node2Vec embeddings successfully separated normal and suspicious behavior
- PCA was used only for visualization, not for detection
- The approach is scalable to large transaction networks since Node2Vec and Isolation Forest operate efficiently on learned embeddings.

These results demonstrate the effectiveness of graph-based unsupervised fraud detection in scenarios with limited labeled data.

## Customization

You can customize the pipeline by modifying:

- **Data generation**: Adjust `NUM_USERS`, `NUM_TRANSACTIONS`, and fraud injection parameters in `generate_data.py`
- **Graph construction**: Modify edge weights or graph structure in `build_graph.py`
- **Embeddings**: Change Node2Vec parameters (dimensions, walk length, etc.) in `node2vec_embed.py`
- **Detection**: Adjust Isolation Forest parameters (contamination, n_estimators) in `anomaly_detection.py`

## Notes

- The project uses a fixed random seed (42) for reproducibility
- The graph is saved as a pickle file for efficient loading
- Node2Vec requires the graph to be undirected internally, but the original graph structure is preserved
- The contamination parameter in Isolation Forest should be adjusted based on your expected fraud rate

## License

This project is provided as-is for educational and research purposes.

## Author

**Vishnu Teja Nunavath**  
B.Tech – Artificial Intelligence  
Indian Institute of Technology Hyderabad  

This project was developed to demonstrate practical expertise in graph-based machine learning, unsupervised anomaly detection, and end-to-end ML pipeline design.
