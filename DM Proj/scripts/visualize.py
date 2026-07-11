import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os

IN_RULES = "../export/apriori_rules.csv"
IN_ITEMSETS = "../export/apriori_itemsets.csv"
OUT_PLOTS_DIR = "../export/plots"

def plot_top_itemsets(itemsets_csv=IN_ITEMSETS, top_n=15):
    if not os.path.exists(itemsets_csv):
        print("Itemsets file not found:", itemsets_csv); return
    df = pd.read_csv(itemsets_csv)
    df = df.sort_values("support", ascending=False).head(top_n)
    labels = df['itemsets'].astype(str) if 'itemsets' in df.columns else df['itemset']
    plt.figure(figsize=(10,6))
    plt.barh(range(len(df)), df['support'][::-1])
    plt.yticks(range(len(df)), labels[::-1])
    plt.xlabel("Support")
    plt.title("Top frequent itemsets")
    os.makedirs(OUT_PLOTS_DIR, exist_ok=True)
    out = os.path.join(OUT_PLOTS_DIR, "top_itemsets.png")
    plt.tight_layout()
    plt.savefig(out)
    plt.close()
    print("Saved:", out)

def plot_rule_network(rules_csv=IN_RULES, top_n=30):
    if not os.path.exists(rules_csv):
        print("Rules file not found:", rules_csv); return
    df = pd.read_csv(rules_csv)
    
    df = df.sort_values("lift", ascending=False).head(top_n)
    G = nx.DiGraph()
    for _, row in df.iterrows():
        a = row['antecedents']
        c = row['consequents']
        conf = row.get('confidence', 0.0)
        lift = row.get('lift', 0.0)
        
        G.add_node(a)
        G.add_node(c)
        G.add_edge(a, c, weight=conf, lift=lift)
    plt.figure(figsize=(12,8))
    pos = nx.spring_layout(G, k=0.7)
    nx.draw_networkx_nodes(G, pos, node_size=1400)
    nx.draw_networkx_labels(G, pos, font_size=9)
    edges = G.edges()
    weights = [G[u][v]['weight']*3 for u,v in edges]
    nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=15, width=weights)
    os.makedirs(OUT_PLOTS_DIR, exist_ok=True)
    out = os.path.join(OUT_PLOTS_DIR, "rule_network.png")
    plt.title("Top association rules (by lift)")
    plt.tight_layout()
    plt.savefig(out)
    plt.close()
    print("Saved:", out)

if __name__ == "__main__":
    plot_top_itemsets()
    plot_rule_network()
