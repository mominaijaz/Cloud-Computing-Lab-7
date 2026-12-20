from flask import Flask
import requests
import requests_cache
from collections import Counter

app = Flask(__name__)

requests_cache.install_cache(
    "crime_api_cache",
    backend="sqlite",
    expire_after=36000
)

LAT = "51.52369"
LNG = "-0.0395857"
DATE = "2026-10"


@app.route("/")
def home():
    url = (
        "https://data.police.uk/api/crimes-street/"
        f"all-crime?lat={LAT}&lng={LNG}&date={DATE}"
    )

    response = requests.get(url, timeout=20)
    response.raise_for_status()
    crimes = response.json()

    counts = Counter(c["category"] for c in crimes)

    categories_url = (
        f"https://data.police.uk/api/crime-categories?date={DATE}"
    )
    categories = requests.get(categories_url, timeout=20).json()
    names = {item["url"]: item["name"] for item in categories}

    outcomes = Counter()
    no_outcome = 0

    for crime in crimes:
        outcome = crime.get("outcome_status")
        if outcome is None:
            no_outcome += 1
        else:
            outcomes[outcome["category"]] += 1

    category_html = "".join(
        f"<li>{names.get(k, k)}: {v}</li>"
        for k, v in counts.most_common()
    )

    outcome_html = "".join(
        f"<li>{k}: {v}</li>"
        for k, v in outcomes.most_common()
    )

    percentage = round(no_outcome / len(crimes) * 100, 2) if crimes else 0

    return f"""
    <h1>UK Police Crime Statistics</h1>
    <p><b>Location:</b> Latitude {LAT}, Longitude {LNG}</p>
    <p><b>Date:</b> {DATE}</p>
    <h2>Total Crimes: {len(crimes)}</h2>

    <h2>Crime Categories</h2>
    <ul>{category_html}</ul>

    <h2>Crime Outcomes</h2>
    <ul>{outcome_html}</ul>

    <p><b>Crimes with no outcome:</b> {no_outcome}</p>
    <p><b>Percentage with no outcome:</b> {percentage}%</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
