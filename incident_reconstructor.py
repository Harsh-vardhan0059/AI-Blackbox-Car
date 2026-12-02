import json
import os


# Get the project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Location of the event log
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "events.json")


def load_events():
    """Load recorded events from the JSON log file."""

    if not os.path.exists(LOG_FILE):
        return []

    try:
        with open(LOG_FILE, "r") as file:
            events = json.load(file)

        if isinstance(events, list):
            return events

        return []

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def reconstruct_event(record):
    """Convert a raw event record into an understandable story."""

    event = record.get("event", "UNKNOWN")
    telemetry = record.get("telemetry", {})
    faults = record.get("faults", [])

    speed = telemetry.get("speed", "unknown")
    rpm = telemetry.get("rpm", "unknown")
    temperature = telemetry.get("temperature", "unknown")
    acceleration = telemetry.get("acceleration", "unknown")
    oil_pressure = telemetry.get("oil_pressure", "unknown")
    vibration = telemetry.get("vibration", "unknown")
    brake = telemetry.get("brake", "unknown")
    driving_state = telemetry.get("driving_state", "unknown")

    # Multiple faults
    if event == "MULTIPLE_FAULTS":

        fault_names = {
            "ENGINE_OVERHEATING": "Engine overheating",
            "LOW_OIL_PRESSURE": "Low oil pressure",
            "EXCESSIVE_VIBRATION": "Excessive engine vibration",
            "HARSH_BRAKING": "Harsh braking",
            "OVERSPEEDING": "Overspeeding",
            "AGGRESSIVE_DRIVING": "Aggressive driving"
        }

        detected_problems = []

        for fault in faults:
            detected_problems.append(
                fault_names.get(fault, fault)
            )

        problems_text = ", ".join(detected_problems)

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"The engine temperature was {temperature} °C, "
            f"oil pressure was {oil_pressure} bar, and vibration "
            f"was {vibration}. "
            f"Acceleration was {acceleration} and brake status "
            f"was {brake}. "
            f"The vehicle state was {driving_state}. "
            f"Multiple abnormal conditions were detected: "
            f"{problems_text}. "
            f"The AI classified this as a CRITICAL severity incident."
        )

    # Engine overheating
    elif event == "ENGINE_OVERHEATING":

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"Engine temperature reached {temperature} °C. "
            f"Oil pressure was {oil_pressure} bar and vibration "
            f"was {vibration}. "
            f"The AI detected engine overheating with HIGH severity."
        )

    # Low oil pressure
    elif event == "LOW_OIL_PRESSURE":

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"Oil pressure dropped to {oil_pressure} bar. "
            f"Engine temperature was {temperature} °C and vibration "
            f"was {vibration}. "
            f"The AI detected low engine oil pressure with HIGH severity."
        )

    # Excessive vibration
    elif event == "EXCESSIVE_VIBRATION":

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"Engine vibration reached {vibration}. "
            f"Engine temperature was {temperature} °C and oil pressure "
            f"was {oil_pressure} bar. "
            f"The AI detected excessive vibration with HIGH severity."
        )

    # Overspeeding
    elif event == "OVERSPEEDING":

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"Acceleration was {acceleration}. "
            f"The AI detected an overspeeding event with MEDIUM severity."
        )

    # Harsh braking
    elif event == "HARSH_BRAKING":

        story = (
            f"The vehicle was travelling at {speed} km/h. "
            f"The vehicle experienced sudden braking with "
            f"acceleration of {acceleration}. "
            f"The AI detected a harsh braking event with MEDIUM severity."
        )

    # Aggressive driving
    elif event == "AGGRESSIVE_DRIVING":

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"Acceleration was {acceleration} and vibration was "
            f"{vibration}. "
            f"The brake status was {brake}. "
            f"The vehicle was classified as {driving_state}. "
            f"The AI detected an aggressive driving pattern "
            f"with MEDIUM severity."
        )

    # Normal operation
    else:

        story = (
            f"The vehicle was travelling at {speed} km/h with "
            f"the engine running at {rpm} RPM. "
            f"Engine temperature was {temperature} °C, "
            f"oil pressure was {oil_pressure} bar, and vibration "
            f"was {vibration}. "
            f"The vehicle was operating normally. "
            f"The AI classified the event as LOW severity."
        )

    return story


def show_latest_event():
    """Display the latest recorded event."""

    events = load_events()

    if not events:
        print("\nNo events found in logs/events.json.")
        print("Run the Blackbox system first to generate events.")
        return

    latest_event = events[-1]

    print("\n")
    print("========================================")
    print("       AI INCIDENT RECONSTRUCTOR")
    print("========================================")

    print("Timestamp:", latest_event.get("timestamp"))
    print("Event:", latest_event.get("event"))
    print("Severity:", latest_event.get("severity"))

    # Display individual faults if available
    if latest_event.get("faults"):
        print("\nDETECTED PROBLEMS")
        print("----------------------------------------")

        for fault in latest_event["faults"]:
            print("-", fault)

    print("\nINCIDENT STORY")
    print("----------------------------------------")

    story = reconstruct_event(latest_event)

    print(story)

    print("----------------------------------------")


if __name__ == "__main__":
    show_latest_event()