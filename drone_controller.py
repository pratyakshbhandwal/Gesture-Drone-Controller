class DummyDrone:
    def __init__(self):
        self.altitude = 1.5  # meters

    def move_up(self):
        print("Drone moving UP")

    def move_down(self):
        print("Drone moving DOWN")

    def move_left(self):
        print("Drone moving LEFT")

    def move_right(self):
        print("Drone moving RIGHT")

    def rotate_yaw(self, rate):
        print(f"Drone rotating yaw at {rate:.2f} rad/s")

    def hold_position(self):
        print("Drone holding position")

    def stop(self):
        print("Drone STOPPED")
