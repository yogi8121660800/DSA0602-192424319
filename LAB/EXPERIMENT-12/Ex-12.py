
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

df = pd.read_csv("Music_Streaming_Tracks.csv")

# QUESTION 1: PCA BIPLOT

features = ["Tempo_BPM", "Energy", "Danceability",
            "Valence", "Duration_sec"]

scaler = StandardScaler()
X = scaler.fit_transform(df[features])

pca = PCA(n_components=2)
scores = pca.fit_transform(X)

loadings = pca.components_.T * np.sqrt(pca.explained_variance_)

plt.figure(figsize=(10, 7))

sns.scatterplot(x=scores[:, 0], y=scores[:, 1],
                hue=df["Genre"], s=120)

for i in range(len(df)):
    plt.text(scores[i, 0], scores[i, 1],
             df["Track_ID"][i])

for i, feature in enumerate(features):
    plt.arrow(0, 0, loadings[i, 0]*2,
              loadings[i, 1]*2,
              color="black", head_width=0.08)

    plt.text(loadings[i, 0]*2.2,
             loadings[i, 1]*2.2, feature)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA Biplot")
plt.axhline(0, color="gray")
plt.axvline(0, color="gray")
plt.legend()
plt.show()

print("Explained Variance:")
print(pca.explained_variance_ratio_)

print("PCA Loadings:")
print(pd.DataFrame(loadings, index=features,
                   columns=["PC1", "PC2"]))


# QUESTION 2: RADAR CHART

radar_features = ["Energy", "Danceability", "Valence"]

selected = df[df["Genre"].isin(
    ["Pop", "Rock", "Classical"])]

angles = np.linspace(0, 2*np.pi, 3, endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(7, 7),
                       subplot_kw={"polar": True})

for _, row in selected.iterrows():

    values = row[radar_features].tolist()
    values += values[:1]

    ax.plot(angles, values, linewidth=2,
            label=row["Genre"])

    ax.fill(angles, values, alpha=0.15)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(radar_features)
ax.set_ylim(0, 1)

plt.title("Music Genre Radar Chart")
plt.legend()
plt.show()


# QUESTION 3: HORIZONTAL LOLLIPOP CHART

plot_df = df.sort_values(
    "Streams_Mn", ascending=False)

plt.figure(figsize=(9, 5))

sns.set_palette("Set2")

colors = sns.color_palette(
    "Set2", n_colors=len(plot_df))

for i, (_, row) in enumerate(plot_df.iterrows()):

    plt.hlines(row["Track_ID"], 0,
               row["Streams_Mn"],
               color=colors[i], linewidth=2)

    plt.scatter(row["Streams_Mn"],
                row["Track_ID"],
                color=colors[i], s=100,
                label=row["Genre"])

    plt.text(row["Streams_Mn"] + 5,
             row["Track_ID"],
             str(row["Streams_Mn"]))

plt.xlabel("Streams (Millions)")
plt.ylabel("Track ID")
plt.title("Music Streaming by Track")
plt.legend(title="Genre", bbox_to_anchor=(1, 1))
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

print(plot_df[["Track_ID", "Genre", "Streams_Mn"]])
