"""API clients for SwimCloud and USASwimming data ingestion."""

import requests
from typing import List, Dict


def fetch_swimcloud_results(api_key: str, swimmer_id: str) -> List[Dict]:
    """Fetch swim results from SwimCloud API for a swimmer.

    Replace the URL and parameters with the real SwimCloud endpoint and docs.
    """
    url = "https://api.swimcloud.com/v1/results"  # placeholder URL
    params = {
        "api_key": api_key,
        "swimmer_id": swimmer_id,
    }
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    # Normalized structure for the example
    results = []
    for item in data.get("results", []):
        results.append({
            "swimmer_id": swimmer_id,
            "event": item.get("event"),
            "distance": item.get("distance"),
            "stroke": item.get("stroke"),
            "time_seconds": item.get("time_seconds"),
            "date": item.get("date"),
            "meet_name": item.get("meet_name"),
        })
    return results


def fetch_usaswimming_results(api_key: str, swimmer_id: str) -> List[Dict]:
    """Fetch USASwimming results for a swimmer.

    Replace the URL and body with the real USASwimming API endpoint and docs.
    """
    url = "https://api.usaswimming.org/v1/results"  # placeholder URL
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
    }
    params = {
        "swimmer_id": swimmer_id,
    }
    response = requests.get(url, headers=headers, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data.get("performance", []):
        results.append({
            "swimmer_id": swimmer_id,
            "event": item.get("event_name"),
            "distance": item.get("distance"),
            "stroke": item.get("stroke"),
            "time_seconds": item.get("time_seconds"),
            "date": item.get("date"),
            "meet_name": item.get("meet_name"),
        })
    return results
