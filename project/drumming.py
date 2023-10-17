from utils.brick import EV3UltrasonicSensor, wait_ready_sensors
from scripts.reset_brick import reset_brick, is_raspberry_pi
import time


DRUM_ARM = Motor("A")
START_BUTTON = TouchSensor(1)

wait_ready_sensors()
print("Done initializing code")

try:
    print("Waiting for START...")
    while not START_BUTTON.is_pressed():
            pass
    print("Start Button pressed. Drumming activated.")
    # DRUM_ARM.set_power(100)
    # DRUM_ARM.set_dps(1)
    DRUM_ARM.set_limits(power=100, dps=1)
    while True:
         pass
except KeyboardInterrupt:
    pass
finally:
    if is_raspberry_pi():
        reset_brick()
    exit()
