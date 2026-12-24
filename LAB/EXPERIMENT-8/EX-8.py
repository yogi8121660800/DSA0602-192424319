
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

# Read CSV file
df = pd.read_csv("/content/Solar_Plant_Generation.csv")
df["Date"] = pd.to_datetime(df["Date"])

# --------------------------------
# QUESTION 1: INVERTER EFFICIENCY
# --------------------------------

df["Efficiency_pct"] = (
    df["AC_Power_kW"] / df["DC_Power_kW"]
) * 100

print("Inverter Efficiency:")
print(df[["Date", "Plant", "Efficiency_pct"]].round(2))

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Date",
    y="Efficiency_pct",
    hue="Plant"
)

plt.title("Inverter Efficiency by Date and Plant")
plt.xlabel("Date")
plt.ylabel("Efficiency (%)")
plt.legend(title="Plant")
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 2: OLS REGRESSION
# --------------------------------

X = sm.add_constant(df["Irradiance_W_m2"])
y = df["AC_Power_kW"]

model = sm.OLS(y, X).fit()

print("\nOLS Regression Summary:")
print(model.summary())

# Prediction values
prediction = model.get_prediction(X).summary_frame()

plot_data = df.copy()
plot_data["Mean_Prediction"] = prediction["mean"]
plot_data["CI_Lower"] = prediction["mean_ci_lower"]
plot_data["CI_Upper"] = prediction["mean_ci_upper"]
plot_data["PI_Lower"] = prediction["obs_ci_lower"]
plot_data["PI_Upper"] = prediction["obs_ci_upper"]

plot_data = plot_data.sort_values("Irradiance_W_m2")

plt.figure(figsize=(9, 5))

plt.scatter(
    plot_data["Irradiance_W_m2"],
    plot_data["AC_Power_kW"],
    label="Actual Data"
)

plt.plot(
    plot_data["Irradiance_W_m2"],
    plot_data["Mean_Prediction"],
    color="black",
    label="OLS Regression Line"
)

plt.fill_between(
    plot_data["Irradiance_W_m2"],
    plot_data["CI_Lower"],
    plot_data["CI_Upper"],
    alpha=0.3,
    label="95% Confidence Band"
)

plt.fill_between(
    plot_data["Irradiance_W_m2"],
    plot_data["PI_Lower"],
    plot_data["PI_Upper"],
    alpha=0.15,
    label="95% Prediction Band"
)

plt.title("Solar Irradiance vs AC Power")
plt.xlabel("Irradiance (W/m²)")
plt.ylabel("AC Power (kW)")
plt.legend()
plt.tight_layout()
plt.show()

# --------------------------------
# QUESTION 3: TEMPERATURE LINE CHART
# --------------------------------

plt.figure(figsize=(10, 6))

for plant in df["Plant"].unique():

    plant_data = df[df["Plant"] == plant].sort_values("Date")

    plt.plot(
        plant_data["Date"],
        plant_data["Module_Temp_C"],
        marker="o",
        label=plant + " Module"
    )

    plt.plot(
        plant_data["Date"],
        plant_data["Ambient_Temp_C"],
        marker="s",
        linestyle="--",
        label=plant + " Ambient"
    )

    # Direct labels at the end of each line
    last = plant_data.iloc[-1]

    plt.text(
        last["Date"],
        last["Module_Temp_C"],
        plant + " Module",
        fontsize=8
    )

    plt.text(
        last["Date"],
        last["Ambient_Temp_C"],
        plant + " Ambient",
        fontsize=8
    )

plt.title("Module and Ambient Temperature Over Three Days")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
