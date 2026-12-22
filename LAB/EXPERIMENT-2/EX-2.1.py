import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv("/content/Air_Quality_Index.csv")
long_data = pd.melt(
    data,
    id_vars=["City", "Station", "Month", "AQI_Category"],
    value_vars=["PM2_5", "PM10", "NO2"],
    var_name="Pollutant",
    value_name="Level"
)
plt.figure(figsize=(12, 6))
ax = sns.barplot(
    data=long_data,
    x="Station",
    y="Level",
    hue="Pollutant"
)
ax.axhline(
    y=60,
    color="red",
    linestyle="--",
    label="Reference Line (60)"
)
plt.title("Pollutant Levels by Station")
plt.xlabel("Station")
plt.ylabel("Pollutant Level (µg/m³)")
plt.xticks(rotation=30)
plt.legend()
plt.tight_layout()
plt.show()
print("Stations exceeding 60 µg/m³:")
print(
    long_data[long_data["Level"] > 60][
        ["Station", "Pollutant", "Level"]
    ]
)
