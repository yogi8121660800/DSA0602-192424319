
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx

df = pd.read_csv("Network_Intrusion_Logs.csv")


# QUESTION 1: LOG SCALE SCATTER PLOT

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Packets",
    y="Bytes_KB",
    hue="Attack_Type",
    s=150
)

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Packets (Log10 Scale)")
plt.ylabel("Bytes KB (Log10 Scale)")
plt.title("Network Traffic Analysis by Attack Type")
plt.grid(True, which="both", alpha=0.3)
plt.legend(title="Attack Type")
plt.tight_layout()
plt.show()


# QUESTION 2: NETWORK GRAPH

G = nx.Graph()

for _, row in df.iterrows():

    attack = row["Attack_Type"]
    defence = row["Detected_By"]

    G.add_node(attack, node_type="Attack")
    G.add_node(defence, node_type="Defence")

    G.add_edge(
        attack,
        defence,
        severity=row["Severity"]
    )

pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(11, 8))

attack_nodes = [
    n for n, d in G.nodes(data=True)
    if d["node_type"] == "Attack"
]

defence_nodes = [
    n for n, d in G.nodes(data=True)
    if d["node_type"] == "Defence"
]

nx.draw_networkx_nodes(
    G, pos, nodelist=attack_nodes,
    node_color="tomato", node_size=1800
)

nx.draw_networkx_nodes(
    G, pos, nodelist=defence_nodes,
    node_color="skyblue", node_size=1800
)

nx.draw_networkx_labels(
    G, pos, font_size=9, font_weight="bold"
)

edge_widths = [
    G[u][v]["severity"]
    for u, v in G.edges()
]

nx.draw_networkx_edges(
    G, pos, width=edge_widths,
    edge_color="gray"
)

plt.title("Network Attack and Defence Graph")
plt.axis("off")
plt.tight_layout()
plt.show()


# QUESTION 3: PIVOT TABLE AND HEATMAP

pivot_table = pd.pivot_table(
    df,
    values="Severity",
    index="Attack_Type",
    columns="Target_Server",
    aggfunc="mean",
    fill_value=0
)

print("Severity Pivot Table:")
print(pivot_table)

plt.figure(figsize=(10, 6))

sns.heatmap(
    pivot_table,
    annot=True,
    cmap="Reds",
    linewidths=0.5,
    fmt=".1f"
)

plt.title("Attack Severity by Attack Type and Target Server")
plt.xlabel("Target Server")
plt.ylabel("Attack Type")
plt.tight_layout()
plt.show()


# ADDITIONAL ANALYSIS

print("\nAttack Counts:")
print(df["Attack_Type"].value_counts())

print("\nAverage Severity by Detection Method:")
print(df.groupby("Detected_By")["Severity"].mean())
