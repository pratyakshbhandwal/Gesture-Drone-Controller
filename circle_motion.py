import time
import math

def circle_around_object(drone, radius=1.0, angular_speed=0.6, duration=8):
    """
    Simulates a drone circling around an object.

    radius: meters
    angular_speed: rad/sec
    duration: seconds
    """

    print("CIRCLE MODE ACTIVATED")
    start_time = time.time()

    while time.time() - start_time < duration:
        # Simulated circular motion to be replaced with actual logic and controls for the drone
        drone.move_right()
        drone.rotate_yaw(angular_speed)

        time.sleep(0.3)

    drone.hold_position()
    print("CIRCLE MODE COMPLETED")
