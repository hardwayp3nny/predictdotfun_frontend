import requests
import json

API_KEY = ""
BASE_URL = "https://api.predict.fun/v1/markets"

def fetch_markets(first=150, after=None):
    headers = {
        'x-api-key': API_KEY
    }
    
    params = {
        'first': first
    }
    
    if after:
        params['after'] = after
    
    try:
        response = requests.get(BASE_URL, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching markets: {e}")
        return None

if __name__ == "__main__":
    result = fetch_markets()
    if result:
        print(json.dumps(result, indent=2))
        print(f"\nTotal markets: {len(result.get('data', []))}")
        print(f"Cursor: {result.get('cursor')}")

