import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
data = pd.read_csv("/content/Crop_Yield_Data.csv")
plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=data,
    x="Rainfall_mm",
    y="Yield_t_ha",
    hue="Crop",
    style="Irrigation",
    s=100
)
lowess = sm.nonparametric.lowess(
    data["Yield_t_ha"],
    data["Rainfall_mm"],
    frac=0.8
)
plt.plot(
    lowess[:, 0],
    lowess[:, 1],
    color="red",
    linestyle="--",
    label="LOWESS"
)
plt.title("Rainfall vs Crop Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (t/ha)")
plt.legend()
plt.show()
