import requests
from collections import Counter

url = "https://data.police.uk/api/crimes-street/all-crime?lat=51.52369&lng=-0.0395857&date=2026-10"

response = requests.get(url, timeout=20)
crimes = response.json()

categories_url = "https://data.police.uk/api/crime-categories?date=2026-10"
categories_response = requests.get(categories_url, timeout=20)
categories = categories_response.json()

counts = Counter(crime["category"] for crime in crimes)

names = {item["url"]: item["name"] for item in categories}

print("Crime Category Statistics")
print("-------------------------")

for category, count in counts.most_common():
    print(names.get(category, category), ":", count)

print("\nTotal crimes:", len(crimes))

if counts:
    highest = counts.most_common(1)[0]
    print("Highest category:", names.get(highest[0], highest[0]))
    print("Highest count:", highest[1])
