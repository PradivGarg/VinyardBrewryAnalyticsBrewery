from pathlib import Path
import json
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data"/ "Raw"
RAW.mkdir(parents=True, exist_ok=True)

def save_json(filename, data):
    path = RAW/ filename
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def fetch_brewries():
    url = "https://api.openbrewerydb.org/v1/breweries?by_country=united_states&per_page=200"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    save_json("open_brewry_db_us_brewries.json", response.json())


def fetch_weather():
    vinyard_sites = [
        {
            "site_id": "VY-NAPA-01",
            "name": "Napa Valley Estate",
            "region": "Napa Valley, CA",
            "latitude": 38.5025,
            "longitude": -122.2654,
            "acres": 92
        },
        {
            "site_id": "VY-SONOMA-02",
            "name": "Sonoma Coast Blocks",
            "region": "Sonoma County, CA",
            "latitude": 38.2919,
            "longitude": -122.4580,
            "acres": 74
        },
        {
            "site_id": "VY-WILLAMETTE-03",
            "name": "Willamette Pinot Blocks",
            "region": "Willamette Valley, OR",
            "latitude": 45.2101,
            "longitude": -123.1987,
            "acres": 63
        },
        {
            "site_id": "VY-FINGER-04",
            "name": "Finger Lakes Riesling Blocks",
            "region": "Finger Lakes, NY",
            "latitude": 42.8689,
            "longitude": -76.9856,
            "acres": 41
        }
    ]

    weather_records = []

    for site in vinyard_sites:
        url = (
            "https://archive-api.open-meteo.com/v1/archive"
            f"?latitude={site['latitude']}&longitude={site['longitude']}"
            "&start_date=2024-01-01&end_date=2025-12-31"
            "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum"
            "&temperature_unit=fahrenheit&precipitation_unit=inch"
            "&timezone=auto"
        )

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        weather_records.append({
            "site": site,
            "source_url": url,
            "weather": response.json()
        })

    save_json("open_meteo_vinyard_weather.json", weather_records)

if __name__ =="__main__":
    fetch_brewries()
    fetch_weather()
    print("Raw open-source data downloaded")