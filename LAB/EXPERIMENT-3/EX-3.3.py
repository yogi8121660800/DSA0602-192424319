import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("/content/Crop_Yield_Data.csv")

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=data,
    x="Irrigation",
    y="Yield_t_ha",
    showmeans=True
)

plt.title("Crop Yield by Irrigation")
plt.xlabel("Irrigation")
plt.ylabel("Yield (t/ha)")

plt.show()

print(data.groupby("Irrigation")["Yield_t_ha"].mean())
