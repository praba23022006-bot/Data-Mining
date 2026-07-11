import pandas as pd
import os
import pickle

INPUT_CSV = "data/simulated_maintenance.csv"

OUT_TXN_CSV = "data/transactions.csv"
OUT_PICKLE = "data/transactions.pkl"

os.makedirs("data", exist_ok=True)

df = pd.read_csv(INPUT_CSV, parse_dates=["Date"])

transactions = []
for weapon_id, group in df.groupby("Weapon_ID"):
    faults = set()
    for f in group["Fault_Codes"].dropna():
        if f.strip() == "":
            continue
        for code in f.split(";"):
            faults.add(code.strip())
    if len(faults) > 0:
        transactions.append(sorted(list(faults)))

with open(OUT_TXN_CSV, "w") as f:
    for t in transactions:
        f.write(",".join(t) + "\n")

with open(OUT_PICKLE, "wb") as f:
    pickle.dump(transactions, f)

print(f"Transactions saved: {len(transactions)}")
print(f"CSV: {OUT_TXN_CSV}")
print(f"Pickle: {OUT_PICKLE}")
