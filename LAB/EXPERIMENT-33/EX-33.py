
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from pandas.plotting import parallel_coordinates
from sklearn.preprocessing import MinMaxScaler

# Read CSV file
df = pd.read_csv("/content/Laptop_Specs_Prices.csv")

# Question 1: Min-Max Scaling
features = [
    "RAM_GB", "Storage_GB", "Weight_kg",
    "Battery_hrs", "Price_Rs"
]

scaler = MinMaxScaler()
df_scaled = df.copy()
df_scaled[features] = scaler.fit_transform(df[features])

# Question 2: Calculate medians
weight_median = df["Weight_kg"].median()
battery_median = df["Battery_hrs"].median()

light_long = df[
    (df["Weight_kg"] < weight_median) &
    (df["Battery_hrs"] > battery_median)
]

# Question 3: Sort prices
df_sorted = df.sort_values("Price_Rs")

processors = df_sorted["Processor"].unique()
cmap = cm.get_cmap("viridis", len(processors))

processor_colors = {
    p: cmap(i) for i, p in enumerate(processors)
}

colors = [
    processor_colors[p] for p in df_sorted["Processor"]
]

# Create one combined output
fig, axes = plt.subplots(1, 3, figsize=(22, 7))

# Chart 1: Parallel Coordinates
parallel_coordinates(
    df_scaled[["Segment"] + features],
    "Segment",
    ax=axes[0],
    colormap="viridis"
)

axes[0].set_title("1. Parallel Coordinates Plot")
axes[0].set_ylabel("Scaled Values")
axes[0].tick_params(axis="x", rotation=30)
axes[0].grid()

# Chart 2: Weight vs Battery
axes[1].scatter(
    df["Weight_kg"],
    df["Battery_hrs"],
    color="green",
    s=100
)

for _, row in df.iterrows():
    axes[1].annotate(
        row["Model_ID"],
        (row["Weight_kg"], row["Battery_hrs"])
    )

axes[1].axvline(
    weight_median,
    color="red",
    linestyle="--",
    label="Median Weight"
)

axes[1].axhline(
    battery_median,
    color="blue",
    linestyle="--",
    label="Median Battery"
)

axes[1].set_title("2. Weight vs Battery Life")
axes[1].set_xlabel("Weight (kg)")
axes[1].set_ylabel("Battery Hours")
axes[1].legend()
axes[1].grid()

# Chart 3: Sorted Price Bar Chart
bars = axes[2].bar(
    df_sorted["Model_ID"],
    df_sorted["Price_Rs"],
    color=colors
)

axes[2].bar_label(bars, padding=3, fmt="%.0f")

axes[2].set_title("3. Laptop Price Comparison")
axes[2].set_xlabel("Laptop Model")
axes[2].set_ylabel("Price (Rs.)")

handles = [
    plt.Rectangle((0, 0), 1, 1, color=processor_colors[p])
    for p in processors
]

axes[2].legend(handles, processors, title="Processor")
axes[2].grid(axis="y")

# Main heading
fig.suptitle(
    "SET 33: LAPTOP SPECIFICATIONS AND PRICING ANALYSIS",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()
plt.savefig("Laptop_Analysis_Combined_Output.png", dpi=300)
plt.show()

# Display results
print("\n===== LAPTOP ANALYSIS RESULTS =====")

print("\nMedian Weight:", weight_median)
print("Median Battery:", battery_median)

print("\nLight and Long-lasting Laptops:")
print(light_long[
    ["Model_ID", "Weight_kg", "Battery_hrs"]
])

print("\nSorted Laptop Prices:")
print(df_sorted[
    ["Model_ID", "Processor", "Price_Rs"]
])

print("\nAverage Price by Segment:")
print(df.groupby("Segment")["Price_Rs"].mean())

print("\nMin-Max Scaled Data:")
print(df_scaled[["Model_ID", "Segment"] + features].round(3))

print("\nAll three charts generated successfully!")
