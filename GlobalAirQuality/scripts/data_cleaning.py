import pandas as pd


df = pd.read_csv("data/raw_aqi.csv")


df = df.rename(columns={
    "AQI Value": "aqi",
    "CO AQI Value": "co",
    "Ozone AQI Value": "o3",
    "NO2 AQI Value": "no2",
    "PM2.5 AQI Value": "pm25",
    "lat": "latitude",
    "lng": "longitude"
})

print("Columns after renaming:", df.columns.tolist())


pollutants = ["aqi", "co", "o3", "no2", "pm25"]
for col in pollutants:
    df[col] = df[col].fillna(df[col].median())

def classify_aqi(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"

df["aqi_category"] = df["aqi"].apply(classify_aqi)


df["pollution_score"] = (
    df["pm25"] * 0.45 +
    df["no2"] * 0.20 +
    df["o3"] * 0.15 +
    df["co"] * 0.20
)

df.to_csv("data/clean_aqi.csv", index=False)

print("✅ clean_aqi.csv created successfully")
print("Final shape:", df.shape)
