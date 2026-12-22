import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv("/content/Air_Quality_Index.csv")
heatmap_data = data.set_index("Station")[
    ["PM2_5", "PM10", "NO2"]
]
plt.figure(figsize=(8, 5))
sns.heatmap(
    heatmap_data,
    annot=True,
    cmap="viridis",
    fmt=".0f"
)
plt.title("Air Pollution Heatmap")
plt.xlabel("Pollutants")
plt.ylabel("Stations")
plt.show()
plt.show()
