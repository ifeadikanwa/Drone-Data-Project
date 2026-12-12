
from codrone_edu.drone import Drone
import time

drone = Drone()
drone.pair()

try:
    for i in range(5):
        print("----------------------")
        print("Battery:", drone.get_battery())
        print("Height:", drone.get_height("cm"))
        print("Roll:", drone.get_angle_x())
        print("Pitch:", drone.get_angle_y())
        print("Yaw:", drone.get_angle_z())

        time.sleep(1)

finally:
    drone.close()
