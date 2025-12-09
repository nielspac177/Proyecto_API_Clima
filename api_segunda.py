import requests
import pandas as pd
from helpers.utils import print_header

def get_pokemon_data(limit=50):
    """
    Fetches data from PokéAPI.
    Retrieves a list of Pokemon and their details (height, weight, base_experience).
    """
    url = "https://pokeapi.co/api/v2/pokemon"
    params = {"limit": limit}
    
    print_header("Fetching Pokemon Data (PokéAPI)")
    
    pokemon_list = []
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        results = response.json().get("results", [])
        
        print(f"Fetching details for {len(results)} pokemon...")
        
        for p in results:
            try:
                # Fetch individual details
                r = requests.get(p["url"])
                if r.status_code == 200:
                    details = r.json()
                    pokemon_list.append({
                        "Name": details["name"],
                        "Height": details["height"],
                        "Weight": details["weight"],
                        "Base_Experience": details["base_experience"]
                    })
            except Exception as e_inner:
                print(f"Failed to fetch details for {p['name']}: {e_inner}")

        df = pd.DataFrame(pokemon_list)
        print(f"Successfully constructed DataFrame with {len(df)} records.")
        return df

    except requests.exceptions.RequestException as e:
        print(f"Error fetching Pokemon list: {e}")
        return pd.DataFrame()

def process_pokemon_data(df):
    """
    Computes basic statistics for the Pokemon data.
    """
    if df.empty:
        print("No data to process.")
        return None
        
    print("\n--- Pokemon Data Statistics ---")
    stats = df.describe()
    print(stats)
    return stats

