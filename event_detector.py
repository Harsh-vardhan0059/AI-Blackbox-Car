def detect_event(data):
    
    speed = data["speed"]
    rpm = data["rpm"]
    temperature = data["temperature"]
    acceleration = data["acceleration"]
    oil_pressure = data["oil_pressure"]
    vibration = data["vibration"]
    brake = data["brake"]
    driving_state = data["driving_state"]

    faults = []

    # Engine overheating
    if temperature > 100:
        faults.append("ENGINE_OVERHEATING")

    # Low oil pressure
    if oil_pressure < 2.0:
        faults.append("LOW_OIL_PRESSURE")

    # Excessive vibration
    if vibration > 1.0:
        faults.append("EXCESSIVE_VIBRATION")

    # Harsh braking
    if brake and acceleration < -0.5:
        faults.append("HARSH_BRAKING")

    # Overspeeding
    if speed > 100:
        faults.append("OVERSPEEDING")

    # Aggressive driving
    if (
        speed > 80
        or rpm > 3500
        or acceleration > 0.7
        or driving_state == "AGGRESSIVE"
    ):
        faults.append("AGGRESSIVE_DRIVING")

    # No faults detected
    if not faults:
        return {
            "event": "NORMAL",
            "severity": "LOW",
            "message": "Vehicle operating normally."
        }

    # Determine severity
    high_severity_faults = [
        "ENGINE_OVERHEATING",
        "LOW_OIL_PRESSURE",
        "EXCESSIVE_VIBRATION"
    ]

    has_high_severity = any(
        fault in high_severity_faults
        for fault in faults
    )

    # Multiple faults = CRITICAL
    if len(faults) >= 2 and has_high_severity:
        severity = "CRITICAL"
        event = "MULTIPLE_FAULTS"
        message = (
            "Multiple vehicle abnormalities detected: "
            + ", ".join(faults)
        )

    # One high-severity fault
    elif has_high_severity:
        severity = "HIGH"
        event = faults[0]
        message = get_fault_message(faults[0])

    # Driving-related fault
    else:
        severity = "MEDIUM"
        event = faults[0]
        message = get_fault_message(faults[0])

    return {
        "event": event,
        "severity": severity,
        "message": message,
        "faults": faults
    }


def get_fault_message(fault):

    messages = {

        "ENGINE_OVERHEATING":
            "Engine temperature exceeded the safe threshold.",

        "LOW_OIL_PRESSURE":
            "Engine oil pressure is below the safe threshold.",

        "EXCESSIVE_VIBRATION":
            "Abnormally high engine vibration detected.",

        "HARSH_BRAKING":
            "Sudden braking event detected.",

        "OVERSPEEDING":
            "Vehicle speed exceeded the configured threshold.",

        "AGGRESSIVE_DRIVING":
            "Aggressive driving pattern detected."
    }

    return messages.get(
        fault,
        "Vehicle abnormality detected."
    )