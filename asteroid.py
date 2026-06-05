import requests
import pandas as pd

API_KEY = "9a1rsC9K0atUsG2nKgOx0kXelo7B7hbPOueoNiVO"

url = "https://api.nasa.gov/neo/rest/v1/feed"

params = {
    "start_date": "2026-05-01",
    "end_date": "2026-05-07",
    "api_key": "9a1rsC9K0atUsG2nKgOx0kXelo7B7hbPOueoNiVO"
}

data = requests.get(url, params=params).json()

rows = []

for date, asteroids in data["near_earth_objects"].items():
    for asteroid in asteroids:
        rows.append({
            "date": date,
            "name": asteroid["name"],
            "absolute_magnitude": asteroid["absolute_magnitude_h"],
            "is_hazardous": asteroid["is_potentially_hazardous_asteroid"]
        })

df = pd.DataFrame(rows)

print(df.head())

df.to_csv("asteroids.csv", index=False)