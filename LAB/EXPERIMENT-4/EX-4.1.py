import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Food_Delivery_Orders.csv")

fig, ax = plt.subplots(1, 3, figsize=(15, 5))

bins = [5, 10, 15]

for i in range(3):
    ax[i].hist(data["Delivery_Time_min"], bins=bins[i])
    ax[i].set_title("Bin Width = " + str(bins[i]))
    ax[i].set_xlabel("Delivery Time")
    ax[i].set_ylabel("Frequency")

plt.tight_layout()
plt.show()
