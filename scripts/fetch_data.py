"""Download annual CPI inflation data from the World Bank API."""

import json
from pathlib import Path

import requests

# Countries included in this project (ISO-3 country codes).
COUNTRIES = ["USA", "DEU", "JPN", "KOR", "CHN", "IRN", "IND", "TUR"]

# World Bank indicator: Inflation, consumer prices (annual %).
INDICATOR = "FP.CPI.TOTL.ZG"
START_YEAR = 1976
END_YEAR = 2025

API_URL = (
    f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}"
    f"/indicator/{INDICATOR}"
)


def main():
    # Save the downloaded file in the project's data folder.
    project_root = Path(__file__).resolve().parent.parent
    output_file = project_root / "data" / "inflation_raw.json"

    params = {
        "date": f"{START_YEAR}:{END_YEAR}",
        "format": "json",
        "per_page": 1000,
    }

    print("Downloading inflation data from the World Bank...")

    try:
        response = requests.get(API_URL, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as error:
        print(f"Download failed: {error}")
        return
    except ValueError:
        print("Download failed: the API did not return valid JSON.")
        return

    # The World Bank API returns a two-part JSON response:
    # [metadata, observations].
    if not isinstance(data, list) or len(data) < 2 or not isinstance(data[1], list):
        print("Download failed: the API returned an unexpected response format.")
        return

    observations = data[1]
    if not observations:
        print("No observations were returned. The file was not saved.")
        return

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

    print(f"Downloaded {len(observations)} observations.")
    print(f"Data saved to: {output_file}")


if __name__ == "__main__":
    main()
