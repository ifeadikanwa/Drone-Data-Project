import time
import json
import math
import random
import argparse
from kafka import KafkaProducer

parser = argparse.ArgumentParser()
parser.add_argument("--simulate", action="store_true")
args = parser.parse_args()

producer = None
drone = None

try:
    producer = KafkaProducer(
        bootstrap_servers="localhost:9092",
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )

    if not args.simulate:
        from codrone_edu.drone import Drone
        from codrone_edu.protocol import ModeFlight

        drone = Drone()
        drone.pair()

        input("Press Enter when ready to fly using the controller.")
    else:
        print("Running in SIMULATION mode.")

    print("Starting telemetry collection...")

    for i in range(120):
        start = time.monotonic()

        if args.simulate:
            data = {
                "timestamp": time.time(),
                "height": round(80 + 30 * math.sin(i / 10), 2),
                "pitch": round(random.uniform(-10, 10), 2),
                "roll": round(random.uniform(-8, 8), 2),
                "yaw": round(random.uniform(-30, 30), 2),
                "battery": round(100 - i * 0.08, 2),
            }

        else:
            # Stop collecting if the drone reports a crash or error
            flight_state = drone.get_flight_state()

            if flight_state in (ModeFlight.Accident, ModeFlight.Error, ModeFlight.Stop):
                print(f"Flight stopped: {flight_state}")
                break

            data = {
                "timestamp": time.time(),
                "height": float(drone.get_height("cm")),
                "pitch": float(drone.get_angle_y()),
                "roll": float(drone.get_angle_x()),
                "yaw": float(drone.get_angle_z()),
                "battery": float(drone.get_battery()),
            }

        # Send the current reading to Kafka
        producer.send("drone_telemetry", data)

        print(f"Reading {i + 1}/120: {data}")

        # Aim to collect a reading every 0.5 seconds
        elapsed = time.monotonic() - start
        time.sleep(max(0, 0.5 - elapsed))

# Handle manual interruption
except KeyboardInterrupt:
    print("\nCollection stopped manually.")

# Handle unexpected errors
except Exception as error:
    print(f"\nTelemetry collection stopped: {error}")
    raise SystemExit(1)

finally:
    # Send remaining messages and close the Kafka connection
    if producer is not None:
        try:
            producer.flush(timeout=10)
        except Exception as error:
            print(f"Kafka flush failed: {error}")

        try:
            producer.close(timeout=5)
        except Exception as error:
            print(f"Kafka connection error: {error}")

    # Close the drone connection
    if drone is not None:
        try:
            drone.close()
        except Exception as error:
            print(f"Drone connection error: {error}")

    print("Telemetry collection ended.")
