
from flask import Flask, render_template, jsonify
import json
import os

from ai.incident_reconstructor import reconstruct_event

app = Flask(__name__)

LOG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "logs",
    "events.json"
)


def load_events():
    if not os.path.exists(LOG_FILE):
        return []

    try:
        with open(LOG_FILE, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, FileNotFoundError):
        return []


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/latest")
def latest_event():

    events = load_events()

    if not events:
        return jsonify({
            "status": "NO_DATA",
            "message": "No vehicle data available."
        })

    latest = events[-1].copy()

    # Generate an understandable incident story
    story = reconstruct_event(latest)

    # Add the story to the latest event response
    latest["incident_story"] = story

    return jsonify(latest)


@app.route("/api/history")
def event_history():

    events = load_events()

    return jsonify(events[-20:])


if __name__ == "__main__":
    app.run(debug=False)
