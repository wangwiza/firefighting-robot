from utils.brick import BP, wait_ready_sensors, EV3ColorSensor, Motor
from utils.reset_brick import bp_reset_brick
import color_detection as colo
import time
from Navigation import left_rotation, right_rotation, forward

RIGHT_MOTOR = Motor("A")
LEFT_MOTOR = Motor("D")
RIGHT_CS = EV3ColorSensor(1)
LEFT_CS = EV3ColorSensor(4)

FAST_POWER = 40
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
    time.sleep(0.3)
    stop_both()


def left_rotation(angle: int):
    try:
        LEFT_MOTOR.set_position_relative(int(-angle * ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(angle * ORIENTTODEG))
        LEFT_MOTOR.reset_encoder()
        RIGHT_MOTOR.reset_encoder()
        wait_for_motors()
    except IOError as error:
        print(error)


def right_rotation(angle: int):
    try:
        LEFT_MOTOR.set_position_relative(int(-angle * ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(angle * ORIENTTODEG))
        LEFT_MOTOR.reset_encoder()
        RIGHT_MOTOR.reset_encoder()
        wait_for_motors()
    except IOError as error:
        print(error)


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
            RIGHT_MOTOR.set_power(SLOW_POWER)
        elif right_color == color:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(-SLOW_POWER)
        else:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(SAMPLE_DELAY)
    time.sleep(0.5)
    stop_both()
    print("arrived")


def wait_for_motors():
    while LEFT_MOTOR.get_dps() or RIGHT_MOTOR.get_dps():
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
        left_rotation(90)

    except:
        pass
    finally:
        BP.reset_all()
        exit()


if __name__ == "__main__":
    main()
