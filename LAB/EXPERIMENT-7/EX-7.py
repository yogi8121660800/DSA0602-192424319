
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore

# Read CSV file
df = pd.read_csv("/content/Fitness_Tracker_Data.csv")

# Select numeric columns
numeric = df.select_dtypes(include="number")

# --------------------------------
# QUESTION 1: CORRELATION MATRIX
# --------------------------------

corr = numeric.corr()

print("Correlation Matrix:")
print(corr.round(2))

# Clustered correlogram
sns.clustermap(
    corr,
    cmap="coolwarm",
    annot=True,
    fmt=".2f",
    center=0,
    figsize=(9, 8)
)

plt.suptitle("Clustered Correlation Matrix")
plt.show()

# --------------------------------
# QUESTION 2: SCATTER PLOT AND DENSITY
# --------------------------------

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Daily_Steps",
    y="Sleep_Hours",
    alpha=0.6,
    s=100
)

sns.kdeplot(
    data=df,
    x="Daily_Steps",
    y="Sleep_Hours",
    levels=5,
    color="red"
)

plt.title("Daily Steps vs Sleep Hours")
plt.xlabel("Daily Steps")
plt.ylabel("Sleep Hours")
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 3: STANDARDISED HEATMAP
# --------------------------------

standardized = numeric.apply(zscore)

plt.figure(figsize=(10, 5))

sns.heatmap(
    standardized,
    annot=True,
    cmap="RdBu_r",
    center=0,
    fmt=".2f",
    xticklabels=numeric.columns,
    yticklabels=df["User_ID"]
)

plt.title("Standardised Fitness Data Heatmap")
plt.xlabel("Variables")
plt.ylabel("Users")
plt.tight_layout()
plt.show()
