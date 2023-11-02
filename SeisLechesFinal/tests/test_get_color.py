#!/usr/bin/env python3

"""
This test is used to collect data from the color sensor.
It must be run on the robot.
"""

# Add your imports here, if any
from utils.brick import EV3ColorSensor, wait_ready_sensors, TouchSensor, reset_brick
from time import sleep

DELAY_TIME = 0.05


# complete this based on your hardware setup
CS_SENSOR = EV3ColorSensor(2)

wait_ready_sensors(True) # Input True to see what the robot is trying to initialize! False to be silent.


def collect_color_sensor_data():
    try:
        while True:
            cs_data = CS_SENSOR.get_color_name()  # Get color detected by CS
            print(cs_data)
            sleep(DELAY_TIME)
    except BaseException:  # capture all exceptions including KeyboardInterrupt (Ctrl-C)
        pass
    finally: # After exiting while loop in try block by Ctrl-C
        print("Done collecting CS data")
        reset_brick() # Turn off everything on the brick's hardware, and reset it
        exit()


if __name__ == "__main__":
    collect_color_sensor_data()
