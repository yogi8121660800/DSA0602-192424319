
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.graphics.mosaicplot import mosaic
import plotly.express as px

df = pd.read_csv("Ecommerce_Returns.csv")

# QUESTION 1: MOSAIC PLOT

plt.figure(figsize=(8, 6))

mosaic(df, ["Category", "Returned"],
       title="Category vs Product Returns")

plt.tight_layout()
plt.show()


# QUESTION 2: BOXPLOT WITH STRIPPLOT

plt.figure(figsize=(8, 6))

sns.boxplot(data=df, x="Returned",
            y="Discount_pct", color="lightblue")

sns.stripplot(data=df, x="Returned",
              y="Discount_pct", color="red",
              size=8, jitter=True)

plt.title("Discount Percentage vs Returns")
plt.xlabel("Returned")
plt.ylabel("Discount Percentage")
plt.tight_layout()
plt.show()


# QUESTION 3: PARALLEL CATEGORIES DIAGRAM

fig = px.parallel_categories(
    df,
    dimensions=["Category", "Returned",
                "Return_Reason"],
    title="E-commerce Product Return Analysis",
    color="Price_Rs",
    color_continuous_scale=px.colors.sequential.Teal
)

fig.show()


# ADDITIONAL ANALYSIS

print("Return Rate by Category:")

return_rate = df.groupby("Category")["Returned"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print(return_rate)

print("\nReturn Reason Count:")
print(df[df["Returned"] == "Yes"]["Return_Reason"].value_counts())

print("\nAverage Discount by Return Status:")
print(df.groupby("Returned")["Discount_pct"].mean())
