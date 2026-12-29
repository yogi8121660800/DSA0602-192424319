
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

df = pd.read_csv("/content/Music_Streaming_Tracks.csv")

# QUESTION 1: ROI AND DIVERGING HORIZONTAL BAR CHART

df["ROI"] = ((df["Box_Office_Cr"] - df["Budget_Cr"])
             / df["Budget_Cr"]) * 100

avg_roi = df["ROI"].mean()

df["ROI_Difference"] = df["ROI"] - avg_roi

colors = ["green" if x >= 0 else "red"
          for x in df["ROI_Difference"]]

plt.figure(figsize=(9, 5))

plt.barh(df["Movie_ID"], df["ROI_Difference"],
         color=colors)

plt.axvline(0, color="black", linewidth=1)

plt.xlabel("ROI Difference from Average (%)")
plt.ylabel("Movie ID")
plt.title("Movie ROI Compared with Average ROI")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

print("Movie ROI:")
print(df[["Movie_ID", "ROI"]])

print("Average ROI:", avg_roi)


# QUESTION 2: LOG-LOG SCATTER PLOT

plt.figure(figsize=(8, 6))

plt.scatter(df["Budget_Cr"], df["Box_Office_Cr"],
            s=100)

min_value = min(df["Budget_Cr"].min(),
                df["Box_Office_Cr"].min())

max_value = max(df["Budget_Cr"].max(),
                df["Box_Office_Cr"].max())

plt.plot([min_value, max_value],
         [min_value, max_value],
         color="red", linestyle="--",
         label="Break-even line (y=x)")

for i in range(len(df)):
    plt.text(df["Budget_Cr"][i],
             df["Box_Office_Cr"][i],
             df["Movie_ID"][i])

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Budget (Crores) - Log Scale")
plt.ylabel("Box Office (Crores) - Log Scale")
plt.title("Movie Budget vs Box Office")
plt.legend()
plt.grid(True, which="both", alpha=0.3)
plt.show()


# QUESTION 3: TREEMAP

fig = px.treemap(
    df,
    path=["Language", "Genre"],
    values="Box_Office_Cr",
    title="Movie Box Office Collections by Language and Genre",
    color="Box_Office_Cr",
    color_continuous_scale="Viridis"
)

fig.show()

# Language-wise collections
language_total = df.groupby(
    "Language"
)["Box_Office_Cr"].sum().sort_values(
    ascending=False
)

print("Language-wise Box Office Collections:")
print(language_total)
