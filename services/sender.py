import requests
from typing import List, Dict
from config import SCRAPING_ENDPOINT

def send_ads_to_backend(ads: List[Dict]) -> bool:
    """
    Sends list to Spring Boot backend.
    """
    if not ads:
        print("No ads for sending.")
        return False

    try:
        response = requests.post(
            SCRAPING_ENDPOINT,
            json=ads,
            headers={"Content-Type": "application/json"},
            timeout=30
        )

        if response.status_code in (200, 201, 204):
            print(f"Success {len(ads)} ad.")
            return True
        else:
            print(f"Error: {response.status_code} - {response.text}")
            return False

    except Exception as e:
        print(f"Error while sending: {e}")
        return False