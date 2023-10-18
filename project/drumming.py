from utils.brick import EV3UltrasonicSensor, TouchSensor, Motor, wait_ready_sensors
from utils.reset_brick import bp_reset_brick
import time


DRUM_ARM = Motor("A")
START_BUTTON = TouchSensor(2)
EMERGENCY_STOP = TouchSensor(1)

wait_ready_sensors()
print("Done initializing code")


try:
    print("Waiting for START...")
    while not START_BUTTON.is_pressed():
            pass
    print("Start Button pressed. Drumming activated.")
    DRUM_ARM.set_power(100)
    while True:
        if EMERGENCY_STOP.is_pressed():
            break
except KeyboardInterrupt:
    pass
finally:
    bp_reset_brick()
    exit()
