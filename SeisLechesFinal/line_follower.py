from utils.brick import BP, wait_ready_sensors, EV3ColorSensor, Motor
from utils.reset_brick import bp_reset_brick
import color_detection as colo
import time
from Navigation import left_rotation, right_rotation, forward

RIGHT_MOTOR = Motor("A")
LEFT_MOTOR = Motor("D")
RIGHT_CS = EV3ColorSensor(1)
LEFT_CS = EV3ColorSensor(4)

FAST_POWER = 30
SLOW_POWER = 20
SAMPLE_DELAY = 0.02

POWER_LIMIT = 30
SPEED_LIMIT = 720

RW = 2.16
RB = (19 - 0.5) / 2
DISTTODEG = 180 / (3.1416 * RW)
ORIENTTODEG = RB / RW


def stop_both():
    LEFT_MOTOR.set_power(0)
    RIGHT_MOTOR.set_power(0)


def backup():
    LEFT_MOTOR.set_power(-20)
    RIGHT_MOTOR.set_power(-20)
    time.sleep(1) 
    stop_both()


def left_rot(angle: int):
    print("rotating left")
    LEFT_MOTOR.reset_encoder()
    RIGHT_MOTOR.reset_encoder()
    start = RIGHT_MOTOR.get_position()
    LEFT_MOTOR.set_power(-20)
    RIGHT_MOTOR.set_power(20)
    while RIGHT_MOTOR.get_position() < start + (angle - 5) * ORIENTTODEG:
        time.sleep(0.02)
    stop_both()


def right_rot(angle: int):
    print("rotating right")
    LEFT_MOTOR.reset_encoder()
    RIGHT_MOTOR.reset_encoder()
    start = LEFT_MOTOR.get_position()
    LEFT_MOTOR.set_power(20)
    RIGHT_MOTOR.set_power(-20)
    while LEFT_MOTOR.get_position() < start + (angle - 5) * ORIENTTODEG:
        time.sleep(0.02)
    stop_both()


def follow_line(color):
    print("exiting building...")
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    while left_color == "GREEN" or right_color == "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        LEFT_MOTOR.set_power(SLOW_POWER)
        RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    print("following road")
    while not (left_color == "GREEN" or right_color == "GREEN"):
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        if left_color == color:
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(FAST_POWER)
        elif right_color == color:
            LEFT_MOTOR.set_power(FAST_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
        else:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    time.sleep(0.4)
    stop_both()
    print("arrived")


def follow_line_until_fire(color):
    print("exiting building...")
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    while left_color == "GREEN" or right_color == "GREEN":
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        LEFT_MOTOR.set_power(SLOW_POWER)
        RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    print("following road")
    while not (left_color == "GREEN" or right_color == "GREEN"):
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        if left_color == color:
            LEFT_MOTOR.set_power(-SLOW_POWER)
            RIGHT_MOTOR.set_power(FAST_POWER)
        elif right_color == color:
            LEFT_MOTOR.set_power(FAST_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
        else:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    stop_both()
    print("ready to drop the bomb")


def wait_for_motors():
    while LEFT_MOTOR.get_dps() and RIGHT_MOTOR.get_dps():
        time.sleep(0.1)


def main():
    wait_ready_sensors()
    print("in main")
    try:
        # while True:
        #     left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        #     right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        #     print((left_color, right_color))
        #     time.sleep(SAMPLE_DELAY)
        follow_line("RED")
        right_rotation(90)
        follow_line("BLUE")
        follow_line("BLUE")
        left_rotation(90)
        follow_line("RED")
        left_rotation(90)
        follow_line("BLUE")
        left_rotation(90)
        follow_line("RED")
        follow_line("RED")
        right_rotation(90)
        follow_line("BLUE")

    except Exception as e:
        print(e)
    finally:
        BP.reset_all()
        exit()


if __name__ == "__main__":
    main()
