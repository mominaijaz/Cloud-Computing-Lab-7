import requests
import requests_cache
import time

requests_cache.install_cache(
    "crime_api_cache",
    backend="sqlite",
    expire_after=36000
)

requests_cache.clear()

url = "https://data.police.uk/api/crimes-street/all-crime?lat=51.52369&lng=-0.0395857&date=2026-10"

for i in range(2):
    start = time.time()
    response = requests.get(url, timeout=20)
    elapsed = time.time() - start

    print("Request:", i + 1)
    print("Status:", response.status_code)
    print("From cache:", response.from_cache)
    print("Time:", round(elapsed, 3), "seconds")
    print("----------------------")
