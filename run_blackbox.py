import time

from data.vehicle_simulator import generate_vehicle_data
from ai.event_detector import detect_event
from ai.event_logger import log_event


def run_blackbox():

    print("\n========================================")
    print("        AI BLACKBOX SYSTEM")
    print("========================================")

    while True:

        # Generate vehicle telemetry
        telemetry = generate_vehicle_data()

        # Detect the event
        result = detect_event(telemetry)

        # Display telemetry
        print("\n----------------------------------------")
        print("VEHICLE TELEMETRY")
        print("----------------------------------------")

        print("Speed:", telemetry["speed"], "km/h")
        print("RPM:", telemetry["rpm"])
        print("Temperature:", telemetry["temperature"], "°C")
        print("Acceleration:", telemetry["acceleration"])
        print("Oil Pressure:", telemetry["oil_pressure"], "bar")
        print("Vibration:", telemetry["vibration"])
        print("Brake:", telemetry["brake"])
        print("Driving State:", telemetry["driving_state"])

        # Display AI detection result
        print("\nAI EVENT DETECTOR")
        print("----------------------------------------")
        print("Event:", result["event"])
        print("Severity:", result["severity"])
        print("Message:", result["message"])

            # Save event to the black box log
        log_event(
            result["event"],
            result["severity"],
            result["message"],
            telemetry,
            result.get("faults", [])
        )

        time.sleep(1)


if __name__ == "__main__":
    run_blackbox()