import os
import random
import csv

random.seed(42)

# ===== Robust path handling =====
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# ===== Data generation =====
NUM_USERS = 200
NUM_TRANSACTIONS = 3000

users = [f"user_{i}" for i in range(NUM_USERS)]
transactions = []

for _ in range(NUM_TRANSACTIONS):
    sender = random.choice(users)
    receiver = random.choice(users)
    while receiver == sender:
        receiver = random.choice(users)

    amount = round(random.expovariate(1/500), 2)
    transactions.append([sender, receiver, amount])

# Inject fraud-like behavior
fraud_users = random.sample(users, 5)
for fu in fraud_users:
    for _ in range(40):
        receiver = random.choice(users)
        amount = round(random.uniform(5000, 20000), 2)
        transactions.append([fu, receiver, amount])

# ===== Write CSV =====
output_path = os.path.join(DATA_DIR, "transactions.csv")
with open(output_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["sender", "receiver", "amount"])
    writer.writerows(transactions)

print(f"Dataset generated successfully at:\n{output_path}")
