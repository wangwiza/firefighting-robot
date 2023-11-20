from utils.brick import BP, Motor, EV3GyroSensor
from utils.pathfinding import pathfind, get_fires
from line_follower import *
from BlockDeploy import *
from pygame import mixer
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
GYRO_SENSOR = EV3GyroSensor(3)
GYRO_SENSOR.set_mode("ABS")
LEFT_MOTOR.set_limits(75)
RIGHT_MOTOR.set_limits(75)

#function makes robot move forward a certain distance
def forward(dist: int):
    time.sleep(2)
    LEFT_MOTOR.set_position_relative(dist * DISTTODEG)
    RIGHT_MOTOR.set_position_relative(dist * DISTTODEG)




#function performes movements recieved by the pathfinding algorithm, takes movements and fire locations as input
#this function also takes into account the direction the robot is facing and adjusts it with each rotation
def coordinateConversion(movements, fires):
    directions = ["up", "down", "left", "right"]
    current_dir = directions.index("up")
    x = 0
    y = 0
    current_coor = (y,x)
    #loops through each movement and performs the necessary action

    for movement in movements:
        if movement == (0, 1):
            # print("0,1")
            x = x + 1
            current_coor = (y, x)
            if current_dir == directions.index("up"):
                right_rotation_with_gyro(90)
            elif current_dir == directions.index("down"):
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("left"):
                right_rotation_with_gyro(90)
                right_rotation_with_gyro(90)
            current_dir = directions.index("right")
            follow_line("BLUE")
        elif movement == (1, 0):
            y = y + 1
            current_coor = (y, x)
            # print("1,0")
            if current_dir == directions.index("down"):
                left_rotation_with_gyro(90)
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("left"):
                right_rotation_with_gyro(90)
            elif current_dir == directions.index("right"):
                left_rotation_with_gyro(90)
            current_dir = directions.index("up")
            follow_line("RED")
        elif movement == (0, -1):
            x = x - 1
            current_coor = (y, x)
            # print("0,-1")
            if current_dir == directions.index("up"):
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("down"):
                right_rotation_with_gyro(90)
            elif current_dir == directions.index("right"):
                right_rotation_with_gyro(90)
                right_rotation_with_gyro(90)
            current_dir = directions.index("left")
            follow_line("BLUE")
        elif movement == (-1, 0):
            y = y - 1
            current_coor = (y, x)
            # print("-1,0")
            if current_dir == directions.index("up"):
                left_rotation_with_gyro(90)
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("left"):
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("right"):
                right_rotation_with_gyro(90)
            current_dir = directions.index("down")
            follow_line("RED")
        elif movement == (0, 0):
            go_to_fire(current_coor, directions[current_dir], fires)
            print("deliver fire")
        else:
            return current_dir


def main():
    try:
        mixer.music().load("/SeisLechesFinal/music/tokyo_drift.ogg")
        payload = pathfind()
        coordinateConversion(payload[0], payload[1])
        #left_rotation_with_gyro(90)
        #LEFT_MOTOR.set_position_relative(90)
        #RIGHT_MOTOR.set_position_relative(-90)
        #wait_ready_sensors()
        #print(GYRO_SENSOR.get_abs_measure())
    except KeyboardInterrupt:
        BP.reset_all()

if __name__ == '__main__':
    main()
    mixer.music.stop()
    BP.reset_all()
