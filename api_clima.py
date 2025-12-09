import requests
import pandas as pd
from helpers.utils import print_header

def get_climate_data(latitude=-12.0464, longitude=-77.0428):
    """
    Fetches weather data from Open-Meteo API.
    Default coordinates are for Lima, Peru.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m",
        "timezone": "auto"
    }
    
    print_header("Fetching Climate Data (Open-Meteo)")
    print(f"Coordinates: {latitude}, {longitude}")
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Extract hourly data
        hourly = data.get("hourly", {})
        times = hourly.get("time", [])
        temps = hourly.get("temperature_2m", [])
        humidities = hourly.get("relative_humidity_2m", [])
        
        # Create DataFrame
        df = pd.DataFrame({
            "Time": times,
            "Temperature_C": temps,
            "Humidity_Rel_%": humidities
        })
        
        # Convert Time to datetime
        df["Time"] = pd.to_datetime(df["Time"])
        
        print(f"Successfully retrieved {len(df)} records.")
        return df

    except requests.exceptions.RequestException as e:
        print(f"Error fetching climate data: {e}")
        return pd.DataFrame() # Return empty on failure
    except Exception as e:
        print(f"Unexpected error in climate API: {e}")
        return pd.DataFrame()

def process_climate_data(df):
    """
    Computes basic statistics for the climate data.
    """
    if df.empty:
        print("No data to process.")
        return None
    
    stats = df.describe()
    print("\n--- Climate Data Statistics ---")
    print(stats)
    return stats

