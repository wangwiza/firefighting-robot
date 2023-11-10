from utils.brick import BP, wait_ready_sensors, EV3ColorSensor, Motor
import color_detection as colo
import time

RIGHT_MOTOR = Motor("A")
LEFT_MOTOR = Motor("D")
RIGHT_CS = EV3ColorSensor(1)
LEFT_CS = EV3ColorSensor(4)


wait_ready_sensors()


def follow_line(color: str) -> None:
    print("at green intersection")
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    while True:
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        LEFT_MOTOR.set_power(30)
        RIGHT_MOTOR.set_power(30)
        if right_color == 'WOOD' or left_color == 'WOOD':
            break
        time.sleep(0.1)
    print("out of green")
    while True:
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        if left_color == color:
            LEFT_MOTOR.set_power(30)
            RIGHT_MOTOR.set_power(35)
        elif right_color == color:
            LEFT_MOTOR.set_power(35)
            RIGHT_MOTOR.set_power(30)
        elif left_color == "WOOD" and right_color == "WOOD":
            LEFT_MOTOR.set_power(30)
            RIGHT_MOTOR.set_power(30)
        elif left_color == "GREEN" and right_color == "GREEN":
            LEFT_MOTOR.set_power(0)
            RIGHT_MOTOR.set_power(0)

            break
        time.sleep(0.1)

def main():
    print("in main")
    try:
        follow_line('RED')
        time.sleep(5)
        follow_line('RED')
        time.sleep(5)
        follow_line('RED')
        time.sleep(5)
    except:
        pass
    finally:
        BP.reset_all()
        exit()


if __name__ == "__main__":
    main()
