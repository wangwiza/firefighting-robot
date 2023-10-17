#!/usr/bin/env python3


from utils.sound import Sound
import time
from utils.brick import EV3UltrasonicSensor, wait_ready_sensors, reset_brick
from time import sleep


US_SENSOR_DATA_FILE = "../data_analysis/us_sensor.csv"


tone1 = Sound(duration=10, volume=80, pitch="C5")
tone2 = Sound(duration=10, volume=80, pitch="E5")
tone3 = Sound(duration=10, volume=80, pitch="G5")
tone4 = Sound(duration=10, volume=80, pitch="C6")
tone5 = Sound(duration=10, volume=80, pitch="E6")
tone6 = Sound(duration=10, volume=80, pitch="G6")

print("Program start.\nWaiting for sensors to turn on...")

US_SENSOR = EV3UltrasonicSensor(4)

wait_ready_sensors(True) # Input True to see what the robot is trying to initialize! False to be silent.
print("Done waiting.")


def collect_continuous_us_data():
    "Collect continuous data from the ultrasonic sensor between two button presses."
    try:
        print("Starting to collect US distance samples")
        while True:
            
            us_data = US_SENSOR.get_value()  # Float value in centimeters 0, capped to 255 cm
            temp = us_data
            if us_data == 0:
                us_data = temp
            elif (5 < us_data and us_data < 15 and not tone1.is_playing()):
                stop_all()
                tone1.play()
            elif (15 < us_data and us_data < 25 and not tone2.is_playing()):
                stop_all()
                tone2.play()
            elif (25 < us_data and us_data < 35 and not tone3.is_playing()):
                stop_all()
                tone3.play()
            elif (35 < us_data and us_data < 45 and not tone4.is_playing()):
                stop_all()
                tone4.play()
            elif (45 < us_data and us_data < 55 and not tone5.is_playing()):
                stop_all()
                tone5.play()
            elif (55 < us_data and us_data < 65 and not tone6.is_playing()):
                stop_all()
                tone6.play()
            elif((0 < us_data and us_data < 5) or (us_data>65)):
                stop_all()
                
            if us_data is not None: # If None is given, then data collection failed that time
                print(us_data)
            
    except BaseException as e:  # capture all exceptions including KeyboardInterrupt (Ctrl-C)
        print(e)
    finally:
        reset_brick() # Turn off everything on the brick's hardware, and reset it
        print("done")
        exit()
  
def stop_all():
    tone1.stop()
    tone2.stop()
    tone3.stop()
    tone4.stop()
    tone5.stop()
    tone6.stop()
if __name__ == "__main__":
    collect_continuous_us_data()