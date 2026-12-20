from flask import Flask, jsonify

app = Flask(__name__)

records = [
    {
        "id": 1,
        "band": "Pink Floyd",
        "title": "The Dark Side of the Moon",
        "year": 1973
    },
    {
        "id": 2,
        "band": "The Beatles",
        "title": "Abbey Road",
        "year": 1969
    },
    {
        "id": 3,
        "band": "Queen",
        "title": "A Night at the Opera",
        "year": 1975
    },
    {
        "id": 4,
        "band": "Nirvana",
        "title": "Nevermind",
        "year": 1991
    }
]

@app.route('/')
def home():
    return "Welcome to Flask REST API - Lab 4"

@app.route('/records/')
def get_records():
    return jsonify(records)

@app.route('/bands/')
def get_bands():
    bands = sorted(set(record["band"] for record in records))
    return jsonify(bands)

@app.route('/records/<int:record_id>/')
def get_record(record_id):
    record = next((r for r in records if r["id"] == record_id), None)
    if record:
        return jsonify(record)
    return jsonify({"error": "Record not found"}), 404

@app.route('/records/search/<keyword>/')
def search_records(keyword):
    results = [
        r for r in records
        if keyword.lower() in r["title"].lower()
    ]
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
