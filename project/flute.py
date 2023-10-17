from utils.brick import EV3UltrasonicSensor, wait_ready_sensors
from scripts.reset_brick import reset_brick, is_raspberry_pi
import time

FLUTE_US = EV3UltrasonicSensor(1)

wait_ready_sensors()
print("Done initializing code")

try:
    
    
except KeyboardInterrupt:
    pass
finally:
    if is_raspberry_pi():
        reset_brick()
    exit()
