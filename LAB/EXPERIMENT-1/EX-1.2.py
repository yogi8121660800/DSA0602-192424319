import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_excel("/content/EV_Charging_Sessions.xlsx")

plt.figure(figsize=(8, 5))

sns.violinplot(
    data=data,
    x="Charger_Type",
    y="Duration_min"
)

sns.stripplot(
    data=data,
    x="Charger_Type",
    y="Duration_min",
    jitter=True,
    color="black"
)

plt.title("Charging Duration by Charger Type")
plt.xlabel("Charger Type")
plt.ylabel("Duration (Minutes)")

plt.show()

print(data.groupby("Charger_Type")["Duration_min"].median())
