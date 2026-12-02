"""Fetch product data from the practice API."""

import requests

r = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
print(r.status_code)

response = r.json()
print(response['total'])
print(response.keys())