import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = pd.read_csv("/content/Food_Delivery_Performance.csv")

x = data["Distance_km"]
y = data["Delivery_Time_min"]

plt.figure(figsize=(9, 6))

scatter = plt.scatter(
    x,
    y,
    s=data["Order_Value_Rs"],
    c=data["Rating"],
    cmap="viridis",
    alpha=0.8
)

plt.colorbar(scatter, label="Rating")

m, b = np.polyfit(x, y, 1)

plt.plot(x, m*x+b, color="red", label="Regression Line")

plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (min)")
plt.title("Food Delivery Bubble Chart")
plt.legend()

plt.show()

print("Slope:", m)
print("Intercept:", b)
