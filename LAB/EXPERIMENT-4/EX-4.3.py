import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("/content/Food_Delivery_Performance.csv")

data["Travel_Time_min"] = (
    data["Delivery_Time_min"] -
    data["Prep_Time_min"]
)

time_data = data.set_index("Order_ID")[
    ["Prep_Time_min", "Travel_Time_min"]
]

time_data.plot(
    kind="bar",
    stacked=True,
    figsize=(9, 5)
)

plt.title("Preparation and Travel Time")
plt.xlabel("Order ID")
plt.ylabel("Time (Minutes)")
plt.legend()

plt.show()

print(time_data)

print("\nOrders with highest travel time:")
print(time_data.sort_values(
    "Travel_Time_min",
    ascending=False
))
