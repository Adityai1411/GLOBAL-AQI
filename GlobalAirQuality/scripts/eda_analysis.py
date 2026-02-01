import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("data/clean_aqi.csv")

print("Dataset Shape:", df.shape)
print(df.describe())


plt.figure(figsize=(8,5))
sns.histplot(df["aqi"], bins=40, kde=True)
plt.title("Distribution of AQI Values")
plt.xlabel("AQI")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


plt.figure(figsize=(7,5))
sns.countplot(x="aqi_category", data=df, order=[
    "Good", "Moderate", "Unhealthy", "Very Unhealthy", "Hazardous"
])
plt.title("AQI Category Distribution")
plt.xlabel("AQI Category")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

pollutants = ["pm25", "no2", "o3", "co"]

plt.figure(figsize=(10,6))
for col in pollutants:
    sns.scatterplot(x=df[col], y=df["aqi"], label=col, alpha=0.4)

plt.title("Pollutants vs AQI")
plt.xlabel("Pollutant Level")
plt.ylabel("AQI")
plt.legend()
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,6))
sns.heatmap(
    df[["aqi", "pm25", "no2", "o3", "co", "pollution_score"]].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Correlation Between AQI and Pollutants")
plt.tight_layout()
plt.show()

print("✅ EDA completed successfully")
