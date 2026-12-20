import requests
from collections import Counter

url = "https://data.police.uk/api/crimes-street/all-crime?lat=51.52369&lng=-0.0395857&date=2026-10"

response = requests.get(url, timeout=20)
crimes = response.json()

outcomes = Counter()
no_outcome = 0

for crime in crimes:
    outcome = crime.get("outcome_status")

    if outcome is None:
        no_outcome += 1
    else:
        outcomes[outcome["category"]] += 1

print("Crime Outcome Statistics")
print("------------------------")

for name, count in outcomes.most_common():
    print(name, ":", count)

total = len(crimes)
print("\nTotal crimes:", total)
print("Crimes with no outcome:", no_outcome)

if total:
    percentage = (no_outcome / total) * 100
    print("Percentage with no outcome:", round(percentage, 2), "%")

if outcomes:
    print("Most frequent outcome:", outcomes.most_common(1)[0])
