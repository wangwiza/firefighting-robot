from utils.brick import BP, Motor
import time

FORWARD_SPEED = 0
LEFT_MOTOR = Motor("A")
RIGHT_MOTOR = Motor("D")
ROTATION_DEGREES = -795.77
POWER_LIMIT = 10
RW = 2.16
RB = (19 - 0.5) / 2
DISTTODEG = 180 / (3.1416 * RW)
ORIENTTODEG = RB / RW
UNIT_DIST = 33
# angle = 90
speed = 50  # deg/sec

LEFT_MOTOR.set_limits(75)
RIGHT_MOTOR.set_limits(75)


def forward(dist: int):
    time.sleep(2)
    LEFT_MOTOR.set_position_relative(dist * DISTTODEG)
    RIGHT_MOTOR.set_position_relative(dist * DISTTODEG)


def left_rotation(angle: int):
    try:
        time.sleep(2)
        LEFT_MOTOR.set_position_relative(int(angle * ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(-angle * ORIENTTODEG))
    except IOError as error:
        pass


def right_rotation(angle: int):
    try:
        time.sleep(2)
        LEFT_MOTOR.set_position_relative(int(-angle * ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(angle * ORIENTTODEG))
    except IOError as error:
        pass


def coordinateConversion():
    movements = [(0, 1), (1, 0), (0, 1), (0, -1), (1, 0)]
    directions = ["up", "down", "left", "right"]
    current_dir = directions.index("up")
    for movement in movements:
        if movement == (0, 1):
            if current_dir == directions.index("up"):
                right_rotation(90)
            elif current_dir == directions.index("down"):
                left_rotation(90)
            elif current_dir == directions.index("left"):
                right_rotation(90)
                right_rotation(90)
            current_dir = directions.index("right")
            forward(UNIT_DIST)
        elif movement == (1, 0):
            if current_dir == directions.index("down"):
                left_rotation(90)
                left_rotation(90)
            elif current_dir == directions.index("left"):
                right_rotation(90)
            elif current_dir == directions.index("right"):
                left_rotation(90)
            current_dir = directions.index("up")
            forward(UNIT_DIST)
        elif movement == (0, -1):
            if current_dir == directions.index("up"):
                left_rotation(90)
            elif current_dir == directions.index("down"):
                right_rotation(90)
            elif current_dir == directions.index("right"):
                right_rotation(90)
                right_rotation(90)
            current_dir = directions.index("left")
            forward(UNIT_DIST)
        elif movement == (-1, 0):
            if current_dir == directions.index("up"):
                left_rotation(90)
                left_rotation(90)
            elif current_dir == directions.index("left"):
                left_rotation(90)
            elif current_dir == directions.index("right"):
                right_rotation(90)
            current_dir = directions.index("down")
            forward(UNIT_DIST)
        else:
            return current_dir

def main():
    try:
        coordinateConversion()

    except KeyboardInterrupt:
        BP.reset_all()

if __name__ == '__main__':
    main()