import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "events.json")

print("EVENT LOGGER FILE:", os.path.abspath(__file__))
print("LOG FILE LOCATION:", LOG_FILE)


def log_event(event, severity, message, telemetry, faults=None):

    os.makedirs(LOG_DIR, exist_ok=True)

    record = {
    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "event": event,
    "severity": severity,
    "message": message,
    "faults": faults if faults else [],
    "telemetry": telemetry
}

    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as file:
                events = json.load(file)

            if not isinstance(events, list):
                events = []

        except (json.JSONDecodeError, FileNotFoundError):
            events = []
    else:
        events = []

    events.append(record)

    with open(LOG_FILE, "w") as file:
        json.dump(events, file, indent=4)

    print("Event successfully logged.")