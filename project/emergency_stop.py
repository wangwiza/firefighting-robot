from utils.brick import TouchSensor, wait_ready_sensors
from utils.reset_brick import bp_reset_brick


EMERGENCY_STOP = TouchSensor(1)
wait_ready_sensors()
print("Done initializing code")

try:
    print("Starting infinite loop... Press emergency stop to terminate.")
    while True:
        if EMERGENCY_STOP.is_pressed():
            break
except BaseException as e:
    print(e)
finally:
    bp_reset_brick() # resets sensors and brick
    exit() # terminates program
