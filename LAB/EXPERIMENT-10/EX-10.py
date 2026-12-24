import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pywaffle import Waffle

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pywaffle import Waffle

# Read CSV file
df = pd.read_csv("/content/T20_Batting_Stats.csv")

# --------------------------------
# QUESTION 1: GROUPED BAR CHART
# --------------------------------

x = np.arange(len(df))
width = 0.35

plt.figure(figsize=(9, 5))

plt.bar(x - width/2, df["Fours"], width, label="Fours")
plt.bar(x + width/2, df["Sixes"], width, label="Sixes")

plt.xticks(x, df["Player_ID"])
plt.xlabel("Players")
plt.ylabel("Number of Boundaries")
plt.title("Fours and Sixes by Player")
plt.legend()
plt.tight_layout()
plt.show()

# Calculate boundary runs
df["Boundary_Runs"] = 4 * df["Fours"] + 6 * df["Sixes"]

print("Boundary Runs:")
print(df[["Player_ID", "Boundary_Runs"]])

# --------------------------------
# QUESTION 2: WAFFLE CHART
# --------------------------------

p03 = df[df["Player_ID"] == "P03"].iloc[0]

boundary_runs = (
    4 * p03["Fours"] + 6 * p03["Sixes"]
)

other_runs = p03["Runs"] - boundary_runs

boundary_share = boundary_runs / p03["Runs"] * 100

print("P03 Boundary Run Share:", round(boundary_share, 2), "%")

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    columns=10,
    values={
        "Boundary Runs": boundary_runs,
        "Other Runs": other_runs
    },
    title={
        "label": "P03 Boundary Runs Share",
        "loc": "center"
    },
    legend={
        "loc": "lower left",
        "bbox_to_anchor": (0, -0.2)
    }
)

plt.show()

# --------------------------------
# QUESTION 3: SCATTER PLOT
# --------------------------------

plt.figure(figsize=(9, 5))

colors = [
    "red" if sr > 145 else "blue"
    for sr in df["Strike_Rate"]
]

plt.scatter(
    df["Balls_Faced"],
    df["Runs"],
    s=df["Sixes"] * 20,
    c=colors,
    alpha=0.7
)

# Add player labels
for i in range(len(df)):
    plt.annotate(
        df["Player_ID"][i],
        (df["Balls_Faced"][i], df["Runs"][i])
    )

plt.xlabel("Balls Faced")
plt.ylabel("Runs")
plt.title("Balls Faced vs Runs")
plt.tight_layout()
plt.show()
