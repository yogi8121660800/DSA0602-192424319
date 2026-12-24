
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read CSV file
df = pd.read_csv("/content/Smart_Home_Sensors.csv")

# Convert Timestamp into datetime
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# --------------------------------
# QUESTION 1: CO2 TIME SERIES
# --------------------------------

df = df.sort_values("Timestamp")

# Calculate 3-point moving average
df["Moving_Average"] = df["CO2_ppm"].rolling(window=3).mean()

plt.figure(figsize=(9, 5))

plt.plot(df["Timestamp"], df["CO2_ppm"],
         marker="o", label="Raw CO2")

plt.plot(df["Timestamp"], df["Moving_Average"],
         marker="s", label="3-Point Moving Average")

plt.title("CO2 Levels Over Time")
plt.xlabel("Timestamp")
plt.ylabel("CO2 (ppm)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 2: TEMPERATURE BY OCCUPANCY
# --------------------------------

group = df.groupby("Occupancy")["Temperature_C"]

mean_temp = group.mean()
std_temp = group.std().fillna(0)

plt.figure(figsize=(7, 5))

plt.bar(
    ["Unoccupied", "Occupied"],
    [mean_temp.get(0, 0), mean_temp.get(1, 0)],
    yerr=[std_temp.get(0, 0), std_temp.get(1, 0)],
    capsize=5
)

plt.title("Average Temperature by Occupancy")
plt.xlabel("Occupancy")
plt.ylabel("Temperature (C)")
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 3: LIGHT VS CO2
# --------------------------------

plt.figure(figsize=(7, 5))

sns.scatterplot(
    data=df,
    x="Light_Lux",
    y="CO2_ppm",
    hue="Occupancy",
    palette="colorblind",
    s=100
)

plt.title("Light Level vs CO2 Level")
plt.xlabel("Light (Lux)")
plt.ylabel("CO2 (ppm)")
plt.tight_layout()
plt.show()
