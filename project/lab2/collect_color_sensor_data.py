#!/usr/bin/env python3

"""
This test is used to collect data from the color sensor.
It must be run on the robot.
"""

# Add your imports here, if any
from utils.brick import EV3ColorSensor, wait_ready_sensors, TouchSensor, reset_brick
from time import sleep

COLOR_SENSOR_DATA_FILE = "../data_analysis/color_sensor.csv"
DELAY_TIME = 0.05


# complete this based on your hardware setup
CS_SENSOR = EV3ColorSensor(2)
TOUCH_SENSOR = TouchSensor(1)

wait_ready_sensors(True) # Input True to see what the robot is trying to initialize! False to be silent.


def collect_color_sensor_data():
    "Collect color sensor data."
    try:
        output_file = open(COLOR_SENSOR_DATA_FILE, "w")
        while True:
            if TOUCH_SENSOR.is_pressed():
                cs_data = CS_SENSOR.get_rgb()  # Gets a list of three values [R,G,B]
                if None not in cs_data: # All values are not None, therefore get_rgb() succeeded
                    print(cs_data)
                    output_file.write(f"{cs_data}\n")
                else: # Else if None is given, then data collection failed that time, do not write to csv
                    print("None data, ignore")
                while TOUCH_SENSOR.is_pressed(): # Prevents continuous data collection while still pressed, therefore only collects CS data on downward edge.
                    pass
                sleep(DELAY_TIME)
                
    except BaseException:  # capture all exceptions including KeyboardInterrupt (Ctrl-C)
        pass
    finally: # After exiting while loop in try block by Ctrl-C
        print("Done collecting CS distance samples")
        output_file.close()
        reset_brick() # Turn off everything on the brick's hardware, and reset it
        exit()


if __name__ == "__main__":
    collect_color_sensor_data()
