# make a chart to show the weater changes in one city
# import necessary libraries
import requests
import json
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: get weather data from API

# choose a city (e.g., Philadelphia, USA)
latitude = 39.9524
longitude = -75.1636

# API URL
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m"

# send GET request
response = requests.get(url)

# check response status
print("Status Code:", response.status_code)

# convert response to JSON
data = response.json()

# -------------------------------
# Step 2: retrieve and process hourly temperature data
# -------------------------------
hourly_data = data["hourly"]
times = hourly_data["time"]
temperatures = hourly_data["temperature_2m"]

# convert pandas DataFrame
df = pd.DataFrame({
    "time": times,
    "temperature_2m": temperatures
})

# convert time into datetime 
df["time"] = pd.to_datetime(df["time"])

# show the first few rows of the DataFrame
print(df.head())

# -------------------------------
# Step 3: visualize the temperature data
# -------------------------------
plt.figure(figsize=(10,5))
plt.plot(df["time"], df["temperature_2m"], label="Temperature (°C)")
plt.title("Hourly Temperature in Philadelphia, USA")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True)
plt.show()
