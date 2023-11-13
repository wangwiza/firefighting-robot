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
MEDIUM_POWER = 25
SLOW_POWER = 20

POWER_LIMIT = 30
SPEED_LIMIT = 720

RW = 2.16
RB = (19 - 0.5) / 2
DISTTODEG = 180 / (3.14159265 * RW)
ORIENTTODEG = RB / RW
wait_ready_sensors()

def going_straight():
    print("going straight")
    LEFT_MOTOR.set_power(FAST_POWER)
    RIGHT_MOTOR.set_power(FAST_POWER)
    
def swerving_left():
    print("swerving left")
    LEFT_MOTOR.set_power(SLOW_POWER)
    RIGHT_MOTOR.set_power(MEDIUM_POWER)

def swerving_right():
    print("swerving right")
    RIGHT_MOTOR.set_power(SLOW_POWER)
    LEFT_MOTOR.set_power(MEDIUM_POWER)

def motors_stop():
    RIGHT_MOTOR.set_power(0)
    LEFT_MOTOR.set_power(0)

def backup():
    LEFT_MOTOR.set_power(-20)
    RIGHT_MOTOR.set_power(-20)
    time.sleep(0.3)
    motors_stop()

def left_rotation(angle):
    LEFT_MOTOR.set_position(int(-angle * ORIENTTODEG))
    RIGHT_MOTOR.set_position(int(angle * ORIENTTODEG))
    LEFT_MOTOR.reset_encoder()
    RIGHT_MOTOR.reset_encoder()
    wait_for_motors

def right_rotation(angle):
    RIGHT_MOTOR.set_position(int(-angle * ORIENTTODEG))
    LEFT_MOTOR.set_position(int(angle * ORIENTTODEG))
    LEFT_MOTOR.reset_encoder()
    RIGHT_MOTOR.reset_encoder()
    wait_for_motors


def wait_for_motors():
    while LEFT_MOTOR.get_dps() or RIGHT_MOTOR.get_dps():
        time.sleep(1)


def line_follow(color: str) -> None:
    right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
    left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
    while right_color == "GREEN" or left_color == "GREEN":
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        going_straight()
    motors_stop()
    print("out of green")
    time.sleep(1)
    while True:
        right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
        left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
        if left_color == "WOOD" and right_color == "WOOD":
            going_straight()
        elif left_color == color and right_color != color:
            swerving_left()
        elif right_color == color and left_color != color:
            swerving_right()
        elif left_color == "GREEN" and right_color != "GREEN":
            swerving_left()
        elif right_color == "GREEN" and left_color != "GREEN":
            swerving_left()
        elif right_color == "GREEN" and left_color == "GREEN":
            time.sleep(0.35)
            motors_stop()
            
            break
    wait_for_motors

def main():
    print("in main")
    try:
        line_follow("RED")
        time.sleep(2)
        right_rotation(90)
        line_follow("BLUE")
        time.sleep(2)
    except:
        pass
    finally:
        BP.reset_all()
        bp_reset_brick()
        exit()


if __name__ == "__main__":
    main()