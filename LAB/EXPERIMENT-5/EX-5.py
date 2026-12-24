import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV file
df = pd.read_csv("/content/Ride_Hailing_Trips.csv")


# QUESTION 1: Lollipop Chart

# Calculate fare per km
df['Fare_per_km'] = df['Fare_Rs'] / df['Distance_km']

# Average fare by vehicle
avg_fare = df.groupby('Vehicle_Type')['Fare_per_km'].mean()

# Sort highest to lowest
avg_fare = avg_fare.sort_values(ascending=False)

# Draw lollipop chart
plt.figure(figsize=(8, 5))

plt.hlines(y=avg_fare.index, xmin=0,
           xmax=avg_fare.values, color='blue')

plt.plot(avg_fare.values, avg_fare.index,
         'o', color='red')

plt.xlabel("Average Fare per km")
plt.ylabel("Vehicle Type")
plt.title("Average Fare per km by Vehicle")
plt.show()

print(avg_fare)


# QUESTION 2: Linear and Logarithmic Plots

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Linear plot
ax[0].scatter(df['Distance_km'], df['Fare_Rs'])
ax[0].set_title("Linear Scale")
ax[0].set_xlabel("Distance (km)")
ax[0].set_ylabel("Fare (Rs)")

# Logarithmic plot
ax[1].scatter(df['Distance_km'], df['Fare_Rs'])
ax[1].set_xscale('log')
ax[1].set_yscale('log')
ax[1].set_title("Logarithmic Scale")
ax[1].set_xlabel("Distance (km)")
ax[1].set_ylabel("Fare (Rs)")

plt.tight_layout()
plt.show()


# QUESTION 3: Surge Multiplier Line Chart

plt.figure(figsize=(8, 5))

# Separate surge and normal trips
high = df[df['Surge_Multiplier'] > 1.4]
normal = df[df['Surge_Multiplier'] <= 1.4]

# Plot normal trips in grey
plt.plot(normal['Pickup_Hour'],
         normal['Surge_Multiplier'],
         'o-', color='grey', label='Normal Surge')

# Plot high surge trips in red
plt.plot(high['Pickup_Hour'],
         high['Surge_Multiplier'],
         'o', color='red', markersize=10,
         label='High Surge')

# Find highest surge
max_trip = df.loc[df['Surge_Multiplier'].idxmax()]

# Annotate highest surge
plt.annotate(
    "Highest Surge",
    (max_trip['Pickup_Hour'],
     max_trip['Surge_Multiplier']),
    xytext=(10, 10),
    textcoords='offset points',
    arrowprops=dict(arrowstyle='->')
)

plt.xlabel("Pickup Hour")
plt.ylabel("Surge Multiplier")
plt.title("Surge Multiplier by Pickup Hour")
plt.legend()
plt.grid()
plt.show()
