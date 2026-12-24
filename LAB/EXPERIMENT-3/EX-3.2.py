import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

data = pd.read_csv("/content/Crop_Yield_Data.csv")

X = sm.add_constant(data["Fertilizer_kg_ha"])
Y = data["Yield_t_ha"]

model = sm.OLS(Y, X).fit()

print(model.summary())

plt.figure(figsize=(8, 5))

sns.regplot(
    data=data,
    x="Fertilizer_kg_ha",
    y="Yield_t_ha",
    ci=95,
    color="blue"
)

plt.title("Fertilizer vs Crop Yield")
plt.xlabel("Fertilizer (kg/ha)")
plt.ylabel("Yield (t/ha)")

plt.show()
