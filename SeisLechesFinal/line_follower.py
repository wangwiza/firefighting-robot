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
SLOW_POWER = SLOW_POWER

wait_ready_sensors()


def follow_line(color: str) -> None:
    print("at green intersection")
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    while right_color == "GREEN" or left_color == "GREEN":
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        if right_color == color:
            LEFT_MOTOR.set_power(FAST_POWER)
        elif left_color == color:
            RIGHT_MOTOR.set_power(FAST_POWER)
        else:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        time.sleep(0.1)
    print("out of green")
    time.sleep(2)
    while True:
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        if left_color == color:
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(FAST_POWER)
        elif right_color == color:
            LEFT_MOTOR.set_power(FAST_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        elif left_color == "WOOD" and right_color == "WOOD":
            LEFT_MOTOR.set_power(SLOW_POWER)
            RIGHT_MOTOR.set_power(SLOW_POWER)
        elif left_color == "GREEN" and right_color == "GREEN":
            LEFT_MOTOR.set_power(0)
            RIGHT_MOTOR.set_power(0)
            break
        time.sleep(0.1)


def main():
    print("in main")
    try:
        follow_line("RED")
        time.sleep(2)
        right_rotation(45)
        time.sleep(2)
        follow_line("BLUE")
        time.sleep(2)
    except:
        pass
    finally:
        BP.reset_all()
        bp_reset_brick()
        exit()


if __name__ == "__main__":
    main()
