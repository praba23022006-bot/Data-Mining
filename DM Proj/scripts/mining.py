import os
import pickle
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

try:
    import pyfpgrowth
    HAVE_PYFP = True
except Exception:
    HAVE_PYFP = False

IN_PICKLE = "../export/transactions.pkl"
OUT_ITEMSETS = "../export/apriori_itemsets.csv"
OUT_RULES = "../export/apriori_rules.csv"
OUT_FPGROWTH = "../export/fpgrowth_itemsets.csv"

def load_transactions(path=IN_PICKLE):
    with open(path, "rb") as f:
        txns = pickle.load(f)
    return txns

def run_apriori(txns, min_support=0.05, min_confidence=0.6):
    te = TransactionEncoder()
    te_ary = te.fit(txns).transform(txns)
    df = pd.DataFrame(te_ary, columns=te.columns_)
    
    itemsets = apriori(df, min_support=min_support, use_colnames=True)
    
    rules = association_rules(itemsets, metric="confidence", min_threshold=min_confidence)
    return itemsets, rules

def run_fpgrowth(txns, min_support_count=5):
    if not HAVE_PYFP:
        print("pyfpgrowth not available — skipping FP-Growth.")
        return None
    
    patterns = pyfpgrowth.find_frequent_patterns(txns, min_support_count)
    return patterns

def save_itemsets(itemsets, out=OUT_ITEMSETS):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    itemsets_sorted = itemsets.sort_values(["support"], ascending=False)
    itemsets_sorted.to_csv(out, index=False)
    print("Saved apriori itemsets:", out)

def save_rules(rules, out=OUT_RULES):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    
    rules2 = rules.copy()
    rules2["antecedents"] = rules2["antecedents"].apply(lambda x: ",".join(sorted(list(x))))
    rules2["consequents"] = rules2["consequents"].apply(lambda x: ",".join(sorted(list(x))))
    rules2.to_csv(out, index=False)
    print("Saved rules:", out)

def save_fpgrowth(patterns, out=OUT_FPGROWTH):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write("pattern\tsupport_count\n")
        for p, count in patterns.items():
            f.write(f"{','.join(map(str,p))}\t{count}\n")
    print("Saved fp-growth patterns:", out)

if __name__ == "__main__":
    txns = load_transactions()
    print("Transactions loaded:", len(txns))
   
    itemsets, rules = run_apriori(txns, min_support=0.06, min_confidence=0.6)
    print("Apriori itemsets found:", len(itemsets))
    print("Association rules found:", len(rules))
    save_itemsets(itemsets)
    save_rules(rules)
    
    if HAVE_PYFP:
        
        patterns = run_fpgrowth(txns, min_support_count=max(2, int(len(txns)*0.06)))
        save_fpgrowth(patterns)
