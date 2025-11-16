import os
from datetime import datetime
from typing import List, Dict, Any
import requests

API_URL = 'https://fake-api-vycpfa6oca-uc.a.run.app/'

def _validate_date(date: str) -> None:
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in format YYYY-MM-DD")

def get_sales(date: str) -> List[Dict[str, Any]]:
    """
    Get data from sales API for specified date.
    """
    _validate_date(date)

    token = os.getenv("AUTH_TOKEN")
    if not token:
        raise RuntimeError("AUTH_TOKEN environment variable not set")

    url = f"{API_URL}sales?date={date}"
    headers = {"Authorization": f"Bearer {token}"}

    results: List[Dict[str, Any]] = []
    next_page = url

    while next_page:
        response = requests.get(next_page, headers=headers)
        response.raise_for_status()

        data = response.json()
        if "items" not in data:
            raise ValueError("API response missing 'items' field")

        results.extend(data["items"])
        next_page = data.get("next_page")

    return results

