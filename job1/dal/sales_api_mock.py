# Maybe because I'm doing my homework later than the scheduled deadline, 
# my token isn't working, so I created fake data here to test the work.

from typing import List, Dict, Any
from datetime import datetime

def _validate_date(date: str) -> None:
    """
    Checks the date format YYYY-MM-DD
    """
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in format YYYY-MM-DD")

def get_sales(date: str) -> List[Dict[str, Any]]:
    """
    Local mock for testing Job1.
    Returns fake sales data instead of the real API.
    """
    _validate_date(date)


    fake_sales = [
  {
    "client": "Taras Kryvoruchko",
    "purchase_date": "2025-11-09",
    "product": "IPhone",
    "price": 2000
  },
  {
    "client": "Oleh Shvets",
    "purchase_date": "2025-10-26",
    "product": "TV",
    "price": 3000
  },
  {
    "client": "Roman Hladuniak",
    "purchase_date": "2025-10-04",
    "product": "Laptop",
    "price": 4000
  }
]

    return fake_sales
