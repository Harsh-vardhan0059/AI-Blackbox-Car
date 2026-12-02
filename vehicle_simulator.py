import random
import time


def generate_normal_driving():
    speed = random.randint(40, 70)

    rpm = int(speed * 35 + random.randint(-100, 100))

    temperature = round(random.uniform(85, 92), 1)

    acceleration = round(random.uniform(0.0, 0.4), 2)

    oil_pressure = round(random.uniform(3.0, 4.5), 2)

    vibration = round(random.uniform(0.1, 0.4), 2)

    brake = False

    return {
        "speed": speed,
        "rpm": rpm,
        "temperature": temperature,
        "acceleration": acceleration,
        "oil_pressure": oil_pressure,
        "vibration": vibration,
        "brake": brake,
        "driving_state": "NORMAL"
    }


def generate_aggressive_driving():
    speed = random.randint(80, 110)

    rpm = int(speed * 40 + random.randint(-150, 150))

    temperature = round(random.uniform(90, 98), 1)

    acceleration = round(random.uniform(0.7, 1.2), 2)

    oil_pressure = round(random.uniform(2.5, 4.0), 2)

    vibration = round(random.uniform(0.4, 0.8), 2)

    brake = random.choice([True, False])

    return {
        "speed": speed,
        "rpm": rpm,
        "temperature": temperature,
        "acceleration": acceleration,
        "oil_pressure": oil_pressure,
        "vibration": vibration,
        "brake": brake,
        "driving_state": "AGGRESSIVE"
    }


def generate_engine_anomaly():
    speed = random.randint(30, 70)

    rpm = random.randint(2500, 4000)

    temperature = round(random.uniform(98, 110), 1)

    acceleration = round(random.uniform(-0.2, 0.5), 2)

    oil_pressure = round(random.uniform(0.8, 2.0), 2)

    vibration = round(random.uniform(0.8, 1.5), 2)

    brake = False

    return {
        "speed": speed,
        "rpm": rpm,
        "temperature": temperature,
        "acceleration": acceleration,
        "oil_pressure": oil_pressure,
        "vibration": vibration,
        "brake": brake,
        "driving_state": "ENGINE_ANOMALY"
    }


def generate_vehicle_data():

    scenario = random.choices(
        ["normal", "aggressive", "engine_anomaly"],
        weights=[75, 20, 5]
    )[0]

    if scenario == "normal":
        return generate_normal_driving()

    elif scenario == "aggressive":
        return generate_aggressive_driving()

    else:
        return generate_engine_anomaly()


if __name__ == "__main__":

    while True:

        vehicle = generate_vehicle_data()

        print(vehicle)

        time.sleep(1)