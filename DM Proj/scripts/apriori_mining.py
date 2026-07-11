import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

DATA_PATH = "../data/simulated_maintenance.csv"
ITEMSETS_PATH = "../data/apriori_itemsets.csv"
RULES_PATH = "../data/apriori_rules.csv"

df = pd.read_csv(DATA_PATH)

basket = (df
          .groupby(['RecordID', 'Component'])['Component']
          .count().unstack().reset_index().fillna(0)
          .set_index('RecordID'))

basket = basket.applymap(lambda x: 1 if x > 0 else 0)

frequent_itemsets = apriori(basket, min_support=0.1, use_colnames=True)
frequent_itemsets = frequent_itemsets.sort_values(by="support", ascending=False)

rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
rules = rules.sort_values(by="lift", ascending=False)

frequent_itemsets.to_csv(ITEMSETS_PATH, index=False)
rules.to_csv(RULES_PATH, index=False)

print("✅ Frequent itemsets saved to:", ITEMSETS_PATH)
print("✅ Association rules saved to:", RULES_PATH)
