import requests
from pprint import pprint

url = (
    "https://data.police.uk/api/crimes-street/"
    "all-crime?lat=51.52369&lng=-0.0395857&date=2026-10"
)

response = requests.get(url, timeout=20)

if response.ok:
    crimes = response.json()
    print("Number of incidents:", len(crimes))
    pprint(crimes[:3])
else:
    print("Request failed:", response.status_code,
          response.reason)
