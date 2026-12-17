
import requests
import pandas as pd
from pathlib import Path
import time

# API base URL
API_BASE = "https://api.mfapi.in/mf/"

# Six mutual fund schemes
SCHEMES = {
    "125497": "HDFC Top 100 Direct",
    "119551": "SBI Bluechip",
    "120503": "ICICI Bluechip",
    "118632": "Nippon Large Cap",
    "119092": "Axis Bluechip",
    "120841": "Kotak Bluechip"
}

# Folder to store live NAV CSV files
OUTPUT_FOLDER = Path("data/raw/live_nav")
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)


def fetch_nav(scheme_code, scheme_name):

    url = f"{API_BASE}{scheme_code}"

    try:
        print(f"\nFetching: {scheme_name}")
        print(f"Scheme Code: {scheme_code}")

        # Request NAV data with 90-second timeout
        response = requests.get(url, timeout=90)
        response.raise_for_status()

        # Convert API response into JSON
        payload = response.json()

        records = payload.get("data", [])

        if not records:
            print("No NAV records found.")
            return False

        # Create DataFrame
        df = pd.DataFrame(records)

        # Validate columns
        if not {"date", "nav"}.issubset(df.columns):
            print("Unexpected API response format.")
            return False

        # Add scheme information
        df["amfi_code"] = int(scheme_code)
        df["scheme_name"] = scheme_name

        # Save NAV data as CSV
        filename = f"{scheme_code}_nav.csv"
        output_path = OUTPUT_FOLDER / filename

        df.to_csv(output_path, index=False)

        print(f"Successfully saved: {output_path}")
        print(f"Total NAV records: {len(df)}")
        print("\nFirst 3 records:")
        print(df.head(3))

        return True

    except requests.exceptions.Timeout:
        print(f"Timeout error: {scheme_name} API did not respond in time.")
        return False

    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")
        return False

    except (ValueError, KeyError) as error:
        print(f"Data processing error: {error}")
        return False


# Main execution
print("=" * 50)
print("MUTUAL FUND LIVE NAV FETCH")
print("=" * 50)

successful = 0
failed = 0

for code, name in SCHEMES.items():

    result = fetch_nav(code, name)

    if result:
        successful += 1
    else:
        failed += 1

    # Wait 3 seconds between API requests
    time.sleep(3)


# Final summary
print("\n" + "=" * 50)
print("LIVE NAV FETCH SUMMARY")
print("=" * 50)

print(f"Total schemes: {len(SCHEMES)}")
print(f"Successfully fetched: {successful}")
print(f"Failed: {failed}")
print(f"Output folder: {OUTPUT_FOLDER.resolve()}")

print("\nLIVE NAV FETCH COMPLETED!")
