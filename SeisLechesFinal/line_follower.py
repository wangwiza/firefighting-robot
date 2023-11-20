from utils.brick import BP, wait_ready_sensors, EV3ColorSensor, Motor, EV3GyroSensor
from utils.reset_brick import bp_reset_brick
import color_detection as colo
import time

RIGHT_MOTOR = Motor("A")
LEFT_MOTOR = Motor("D")
RIGHT_CS = EV3ColorSensor(1)
LEFT_CS = EV3ColorSensor(4)
GYRO_SENSOR = EV3GyroSensor(3)

FAST_POWER = 40
SLOW_POWER = 30
SAMPLE_DELAY = 0.02

POWER_LIMIT = 30
SPEED_LIMIT = 720

RW = 2.16
RB = (19 - 0.5) / 2
DISTTODEG = 180 / (3.1416 * RW)
ORIENTTODEG = RB / RW


# this function stops both motors
def stop_both():
    LEFT_MOTOR.set_power(0)
    RIGHT_MOTOR.set_power(0)


# this function is used to go reverse for a little bit after deploying a suppressant
def backup():
    LEFT_MOTOR.set_power(-20)
    RIGHT_MOTOR.set_power(-20)
    time.sleep(1.5)
    stop_both()


# this function makes the robot turn left for a {angle} degrees
def left_rot(angle: int):
    # print("rotating left")
    LEFT_MOTOR.reset_encoder()
    RIGHT_MOTOR.reset_encoder()
    start = RIGHT_MOTOR.get_position()
    LEFT_MOTOR.set_power(-20)
    RIGHT_MOTOR.set_power(20)
    while RIGHT_MOTOR.get_position() < start + (angle - 1) * ORIENTTODEG:
        time.sleep(0.02)
    stop_both()

# this function makes the robot turn right for a {angle} degrees
def right_rot(angle: int):
    # print("rotating right")
    LEFT_MOTOR.reset_encoder()
    RIGHT_MOTOR.reset_encoder()
    start = LEFT_MOTOR.get_position()
    LEFT_MOTOR.set_power(20)
    RIGHT_MOTOR.set_power(-20)
    while LEFT_MOTOR.get_position() < start + (angle - 8) * ORIENTTODEG:
        time.sleep(0.02)
    stop_both()

#this function makes a left rotation with the gyro sensor (the last part of the turn is slowed down to make sure the robot does not overshoot)
def left_rotation_with_gyro(angle: int):
        original_angle = GYRO_SENSOR.get_abs_measure()
        LEFT_MOTOR.set_power(-SLOW_POWER)
        RIGHT_MOTOR.set_power(SLOW_POWER)
        while True:
            deg = GYRO_SENSOR.get_abs_measure()
            if deg is None:
                continue
            if deg <= original_angle-angle+30:
                break
            print((GYRO_SENSOR.get_abs_measure(), angle))
            time.sleep(0.02)
        LEFT_MOTOR.set_power(-10)
        RIGHT_MOTOR.set_power(10)
        while True:
            deg = GYRO_SENSOR.get_abs_measure()
            if deg is None:
                continue
            if deg <= original_angle-angle:
                break
            print((GYRO_SENSOR.get_abs_measure(), angle))
            time.sleep(0.02)
        stop_both()


#this function makes a right rotation with the gyro sensor (the last part of the turn is slowed down to make sure the robot does not overshoot)
def right_rotation_with_gyro(angle: int):
        original_angle = GYRO_SENSOR.get_abs_measure()
        LEFT_MOTOR.set_power(SLOW_POWER)
        RIGHT_MOTOR.set_power(-SLOW_POWER)
        while True:
            deg = GYRO_SENSOR.get_abs_measure()
            if deg is None:
                continue
            if deg >= original_angle + angle-30:
                break
            time.sleep(0.02)
        LEFT_MOTOR.set_power(10)
        RIGHT_MOTOR.set_power(-10)
        while True:
            deg = GYRO_SENSOR.get_abs_measure()
            if deg is None:
                continue
            if deg >= original_angle + angle:
                break
            time.sleep(0.02)
        stop_both()


# this function does a 180, and is used after deploying the robot to come back
def demi_tour(color_to_follow: str):
    start = LEFT_MOTOR.get_position()
    LEFT_MOTOR.set_power(20)
    RIGHT_MOTOR.set_power(-20)
    while True:
        while LEFT_MOTOR.get_position() < start + (90 - 8) * ORIENTTODEG:
            pass
        if LEFT_CS == color_to_follow:
            break
        else:
            pass
        time.sleep(0.02)
    stop_both()


# this is the main function that allows for the robot to follow a line of a given {color}
def follow_line(color):
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    while left_color == "GREEN" or right_color == "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        LEFT_MOTOR.set_power(SLOW_POWER)
        RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    while left_color != "GREEN" or right_color != "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        if left_color == color or (left_color == "GREEN" and right_color != "GREEN"):
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(FAST_POWER)
        elif right_color == color or (left_color != "GREEN" and right_color == "GREEN"):
            LEFT_MOTOR.set_power(FAST_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
        else:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    LEFT_MOTOR.set_power(SLOW_POWER)
    RIGHT_MOTOR.set_power(SLOW_POWER)
    time.sleep(0.4)
    stop_both()
    print("arrived")


# this function follows line backwards
def follow_line_backwards(color):
    # print("exiting building...")
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    while left_color == "GREEN" or right_color == "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        LEFT_MOTOR.set_power(-SLOW_POWER)
        RIGHT_MOTOR.set_power(-SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    # print("following road")
    while left_color != "GREEN" or right_color != "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        if left_color == color or (left_color == "GREEN" and right_color != "GREEN"):
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(-FAST_POWER)
            time.sleep(0.05)
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
            time.sleep(0.1)
        elif right_color == color or (left_color != "GREEN" and right_color == "GREEN"):
            LEFT_MOTOR.set_power(-FAST_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
            time.sleep(0.05)
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
            time.sleep(0.1)
        else:
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    LEFT_MOTOR.set_power(-SLOW_POWER)
    RIGHT_MOTOR.set_power(-SLOW_POWER)
    time.sleep(0.2)
    stop_both()
    print("arrived")

#follows line until the robot reaches the fire location. This function is called when we are a distance of 1 away from the fire
def follow_line_until_fire(color):
    # print("exiting building...")
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    while left_color == "GREEN" or right_color == "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        LEFT_MOTOR.set_power(SLOW_POWER)
        RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    # print("following road")
    while left_color != "GREEN" or right_color != "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        if left_color == color or (left_color == "GREEN" and right_color != "GREEN"):
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(FAST_POWER)
        elif right_color == color or (left_color != "GREEN" and right_color == "GREEN"):
            LEFT_MOTOR.set_power(FAST_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
        else:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    print("ready to drop the bomb")


# this function waits until the motors are done moving before executing a function that uses them
def wait_for_motors():
    while LEFT_MOTOR.get_dps() and RIGHT_MOTOR.get_dps():
        time.sleep(0.1)


# this function is here for testing purposes
def main():
    wait_ready_sensors()
    print("in main")
    try:
        right_rotation_with_gyro(180)

    except Exception as e:
        print(e)
    finally:
        BP.reset_all()
        exit()


if __name__ == "__main__":
    main()
    BP.reset_all()
