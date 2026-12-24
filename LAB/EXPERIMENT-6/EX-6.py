import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

# Read the CSV file
df = pd.read_csv("/content/UPI_Transactions_Quarterly.csv")

# Create quarterly time series
df["Date"] = pd.PeriodIndex(
    year=df["Year"],
    quarter=df["Quarter"].str.replace("Q", "").astype(int),
    freq="Q"
).to_timestamp()

df = df.sort_values("Date")
df.set_index("Date", inplace=True)

# --------------------------------
# QUESTION 1: TIME SERIES DECOMPOSITION
# --------------------------------

ts = df["Txn_Volume_Mn"]

result = seasonal_decompose(
    ts,
    model="additive",
    period=4
)

result.plot()
plt.suptitle("UPI Transaction Volume - Seasonal Decomposition")
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 2: LINEAR AND LOG SCALE
# --------------------------------

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Linear scale
ax[0].plot(df.index, df["Txn_Volume_Mn"], marker="o")
ax[0].set_title("UPI Transaction Volume - Linear Scale")
ax[0].set_xlabel("Quarter")
ax[0].set_ylabel("Transaction Volume (Millions)")
ax[0].tick_params(axis="x", rotation=45)

# Log scale
ax[1].plot(df.index, df["Txn_Volume_Mn"], marker="o")
ax[1].set_yscale("log")
ax[1].set_title("UPI Transaction Volume - Log Scale")
ax[1].set_xlabel("Quarter")
ax[1].set_ylabel("Transaction Volume (Millions)")
ax[1].tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.show()
df["QoQ_Growth_pct"] = df["Txn_Volume_Mn"].pct_change() * 100

print("Quarter-on-Quarter Growth:")
print(df[["Quarter", "Year", "QoQ_Growth_pct"]].round(2))
plt.figure(figsize=(10, 5))

plt.stackplot(
    df.index,
    df["P2P_Share_pct"],
    df["P2M_Share_pct"],
    labels=["P2P Payments", "P2M Payments"],
    alpha=0.8
)

plt.title("UPI P2P and P2M Payment Share")
plt.xlabel("Quarter")
plt.ylabel("Payment Share (%)")
plt.legend(loc="upper left")
plt.ylim(0, 100)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show() 
