import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = pd.read_excel("/content/EV_Charging_Sessions.xlsx")

hours = data["Start_Hour"]
energy = data["Energy_kWh"]

angles = 2 * np.pi * hours / 24
width = 2 * np.pi / 24

fig, ax = plt.subplots(
    subplot_kw={'projection': 'polar'},
    figsize=(7, 6)
)

ax.bar(angles, energy, width=width)

ax.set_title("Radial Bar Chart")
plt.show()

plt.figure(figsize=(8, 5))
plt.bar(hours, energy)

plt.xlabel("Start Hour")
plt.ylabel("Energy (kWh)")
plt.title("Cartesian Bar Chart")
plt.show()
