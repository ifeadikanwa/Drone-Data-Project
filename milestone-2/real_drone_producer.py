import time
import json
import math
import random
import argparse
from kafka import KafkaProducer

parser = argparse.ArgumentParser()
parser.add_argument("--simulate", action="store_true")
args = parser.parse_args()

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

drone = None

try:
    if not args.simulate:
        from codrone_edu.drone import Drone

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
                "battery": round(100 - i * 0.08, 2)
            }
        else:
            data = {
                "timestamp": time.time(),
                "height": float(drone.get_height("cm")),
                "pitch": float(drone.get_angle_x()),
                "roll": float(drone.get_angle_y()),
                "yaw": float(drone.get_angle_z()),
                "battery": float(drone.get_battery())
            }

        producer.send("drone_telemetry", data)

        print(f"Reading {i + 1}/120: {data}")

        elapsed = time.monotonic() - start
        time.sleep(max(0, 0.5 - elapsed))

except KeyboardInterrupt:
    print("\nCollection stopped.")

finally:
    producer.flush()
    producer.close()

    if drone is not None:
        drone.close()

    print("Telemetry collection completed.")