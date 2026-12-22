import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("/content/Air_Quality_Index.csv")

order = [
    "Good",
    "Satisfactory",
    "Poor",
    "Very Poor",
    "Severe"
]

data["AQI_Category"] = pd.Categorical(
    data["AQI_Category"],
    categories=order,
    ordered=True
)

plt.figure(figsize=(9, 5))

sns.countplot(
    data=data,
    x="AQI_Category",
    order=order,
    palette=sns.color_palette("Reds", 5)
)

plt.title("Number of Readings by AQI Category")
plt.xlabel("AQI Category")
plt.ylabel("Number of Readings")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

print("AQI Category Count:")
print(data["AQI_Category"].value_counts().reindex(order))

print("\nAQI Category by Month:")
print(pd.crosstab(data["Month"], data["AQI_Category"]))
