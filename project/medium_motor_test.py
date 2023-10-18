from utils.brick import Motor, reset_brick, wait_ready_sensors
import time

motor = Motor("A")
wait_ready_sensors()
print("Done initializing code")

try:
    motor.set_dps(1)
    while True:
        motor.set_power(100)
        time.sleep(1)
        motor.set_power(-100)
        time.sleep(1)
except KeyboardInterrupt:
    motor.set_power(0)
    reset_brick()
    exit()
