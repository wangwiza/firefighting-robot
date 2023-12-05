from utils.brick import BP, Motor, EV3GyroSensor
from utils.pathfinding import pathfind, get_fires
from line_follower import *
from BlockDeploy import *
import simpleaudio as sa
import time

FORWARD_SPEED = 0
LEFT_MOTOR = Motor("D")
RIGHT_MOTOR = Motor("A")
ROTATION_DEGREES = -795.77
POWER_LIMIT = 10
RW = 2.16
RB = (19 - 0.5) / 2
DISTTODEG = 180 / (3.1416 * RW)
ORIENTTODEG = RB / RW
UNIT_DIST = 33
speed = 50  # deg/sec
GYRO_SENSOR = EV3GyroSensor(3)
GYRO_SENSOR.set_mode("ABS")
LEFT_MOTOR.set_limits(75)
RIGHT_MOTOR.set_limits(75)

#converts the coordinates from the pathfinding algo into robot movements
def coordinateConversion(movements, fires):
    directions = ["up", "down", "left", "right"]
    current_dir = directions.index("up")
    x = 0
    y = 0
    current_coor = (y,x) #setting initial coordinates
    
    #loops through each movement and performs the necessary action
    for movement in movements:
        if movement == (0, 1):
            x = x + 1
            current_coor = (y, x) #function updates the coordinates of the robot at each movement
            if current_dir == directions.index("up"): #function catches the different movement directions, and performs the necesarry rotation
                right_rotation_with_gyro(90)
            elif current_dir == directions.index("down"):
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("left"):
                right_rotation_with_gyro(90)
                right_rotation_with_gyro(90)
            current_dir = directions.index("right") #we set the new direction the robot is facing
            follow_line("BLUE")  #follow the line after the rotation
        elif movement == (1, 0):
            y = y + 1
            current_coor = (y, x)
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
            x = x-1
            current_coor = (y,x)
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
            y = y-1
            current_coor = (y,x)
            if current_dir == directions.index("up"):
                left_rotation_with_gyro(90)
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("left"):
                left_rotation_with_gyro(90)
            elif current_dir == directions.index("right"):
                right_rotation_with_gyro(90)
            current_dir = directions.index("down")
            follow_line("RED")
        elif movement == (0,0):
            current_dir = go_to_fire(current_coor,directions[current_dir],fires)
            print("Current dir returned in navigation:" + directions[current_dir])
    return current_dir


def main():
    try:
        while True:
            wait_ready_sensors()
            #mixer.music().load("/SeisLechesFinal/music/tokyo_drift.ogg")
            PLATFORM_MOTOR.reset_encoder()
            wave = sa.WaveObject.from_wave_file("music/tokyo_drift.wav")
            payload = pathfind()
            tokyo_drift = wave.play()
            last_dir = coordinateConversion(payload[0], payload[1])
            tokyo_drift.stop()
            wave = sa.WaveObject.from_wave_file("music/mario_complete.wav")
            mario = wave.play()
            PLATFORM_MOTOR.set_position(0)
            if last_dir == 1:
                right_rotation_with_gyro(180)
            else:
                right_rotation_with_gyro(90)
            mario.wait_done()
            print("nani")
    except Exception as e:
        print(e)
    finally:
        sa.stop_all()
        BP.reset_all()

if __name__ == '__main__':
    main()
    #mixer.music.stop()
    BP.reset_all()