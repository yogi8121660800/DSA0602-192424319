import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel("/content/EV_Charging_Sessions.xlsx")

data["Cost_per_kWh"] = (
    data["Cost_Rs"] / data["Energy_kWh"]
)

print("Cost per kWh:")
print(data[["Session_ID", "Cost_per_kWh"]])

city_cost = data.groupby("Station_City")[
    "Cost_per_kWh"
].mean().sort_values(ascending=False)

print("\nAverage Cost by City:")
print(city_cost)

plt.figure(figsize=(8, 5))

plt.scatter(
    city_cost.values,
    city_cost.index,
    s=100
)

plt.xlabel("Average Cost per kWh (Rs)")
plt.ylabel("Station City")
plt.title("Cleveland Dot Plot")

plt.grid(axis="x")
plt.show()
