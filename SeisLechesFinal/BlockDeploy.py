from utils.brick import BP, Motor, wait_ready_sensors
import time
import math
from line_follower import *
#from pygame import mixer
import simpleaudio as sa

PUSH_MOTOR = Motor("B")
PUSH_MOTOR.set_limits(15)
PLATFORM_MOTOR = Motor("C")
PLATFORM_MOTOR.set_limits(20)
#PLATFORM_MOTOR.set_power(20)
color_dict = {"A": 0, "B": 55, "C": 128, "D": 180, "E": -128, "F": -55}
#               BLUE    YELLOW   PURPLE    RED    ORANGE   GREEN

wait_ready_sensors()

# this function pushes the block
def push():
    # time.sleep(0.1)
    PUSH_MOTOR.set_position_relative(90)


# this function brings the pusher back to its original position
def back():
    # time.sleep(0.1)
    PUSH_MOTOR.set_position_relative(-90)


# this function stops the motors from performing another action if they are already turning
def wait_for_turning():
    while PLATFORM_MOTOR.get_dps():
        time.sleep(0.1)


# [(1,2,'B'),(3,3,'A'),(0,2,'C')]
def rotate_platform_to(pos: int) -> None:
    start = PLATFORM_MOTOR.get_position()
    if pos < start:
        PLATFORM_MOTOR.set_power(-20)
        while PLATFORM_MOTOR.get_position() > pos + 15:
            print((pos, PLATFORM_MOTOR.get_position()))
            time.sleep(0.02)
        PLATFORM_MOTOR.set_power(-10)
        while PLATFORM_MOTOR.get_position() > pos:
            print((pos, PLATFORM_MOTOR.get_position()))
            time.sleep(0.02)
    elif pos > start:
        PLATFORM_MOTOR.set_power(20)
        while PLATFORM_MOTOR.get_position() < pos - 15:
            print((pos, PLATFORM_MOTOR.get_position()))
            time.sleep(0.02)
        PLATFORM_MOTOR.set_power(10)
        while PLATFORM_MOTOR.get_position() < pos:
            print((pos, PLATFORM_MOTOR.get_position()))
            time.sleep(0.02)
    PLATFORM_MOTOR.set_power(0)
    

# this function chooses and kicks the appropriate block
def kick_block(fire_type: str) -> None:
    print("Current platform position" + str(PLATFORM_MOTOR.get_position()))
    print("Need to get to " + str(color_dict.get(fire_type)))
    time.sleep(1)
   # PLATFORM_MOTOR.reset_encoder()
    print("turning now...")
    rotate_platform_to(color_dict.get(fire_type))
    print("After turn platform position" + str(PLATFORM_MOTOR.get_position()))
    print("Pushing now..")
    PUSH_MOTOR.set_position_relative(-90)
    time.sleep(0.4)
    wave = sa.WaveObject.from_wave_file("music/vine_boom.wav")
    play_obj = wave.play()
    time.sleep(0.6)
    print("kicker going back...")
    PUSH_MOTOR.set_position_relative(90)
    time.sleep(2)
    PLATFORM_MOTOR.set_position(0)
    # back()


# this function goes to a fire, deploys the suppressant, and comes back
def fire_manoeuvre(color_to_follow: str, fire_type: str) -> None:
    print("IN FIRE MANOVER")
    follow_line_until_fire(color_to_follow)
    kick_block(fire_type)
    backup()
    right_rotation_with_gyro(180)
    #demi_tour(color_to_follow)
    #backup()
    #follow_line_backwards(color_to_follow)
    #right_rot(180)
    follow_line(color_to_follow)


# this function determines what's the position of the fire relative to the robot and uses fire_manoeuvre()
def go_to_fire(current_coord: tuple[int, int], current_dir: str, fire_list: list[tuple]) -> int:
    directions = ["up", "down", "left", "right"]
    for fire in fire_list:
        # we choose the next fire to go to and set its relative position to the robot
        # as well as the color of the street it has to go on
        if (
            math.sqrt(
                (fire[0] - current_coord[0]) ** 2 + (fire[1] - current_coord[1]) ** 2
            )
            == 1
        ):
            y = fire[0] - current_coord[0]
            x = fire[1] - current_coord[1]
            movement = [y, x]
            # drum roll...
            wave = sa.WaveObject.from_wave_file("music/kahoot.wav")
            kahoot = wave.play()
            if current_dir == "right":
                if movement == [0, 1]:
                    relative_fire_position = "infront"  # BLUE
                    color_to_follow = "BLUE"
                    endDirection = directions.index("left")
                if movement == [1,0]:
                    relative_fire_position = "onleft" #RED
                    color_to_follow = "RED"
                    endDirection = directions.index("down")
                if movement == [-1,0]:
                    relative_fire_position = "onright" #RED
                    color_to_follow = "RED"
                    endDirection = directions.index("up")
            if current_dir == "left":
                if movement == [0, -1]:
                    relative_fire_position = "infront"  # BLUE
                    color_to_follow = "BLUE"
                    endDirection = directions.index("right")
                if movement == [-1,0]:
                    relative_fire_position = "onleft" #RED
                    color_to_follow = "RED"
                    endDirection = directions.index("up")
                if movement == [1,0]:
                    relative_fire_position = "onright" #RED
                    color_to_follow = "RED"
                    endDirection = directions.index("down")
            if current_dir == "up":
                print("current dir is up in go to fire")
                if movement == [1,0]:
                    print("I'm a dumbass cuz fire isn't up")
                    relative_fire_position = "infront" #RED
                    color_to_follow = "RED"
                    endDirection = directions.index("down")
                if movement == [0,-1]:
                    relative_fire_position = "onleft" #BLUE
                    color_to_follow = "BLUE"
                    endDirection = directions.index("right")
                if movement == [0,1]:
                    relative_fire_position = "onright" #BLUE
                    color_to_follow = "BLUE"
                    endDirection = directions.index("left")
            if current_dir == "down":
                if movement == [-1, 0]:
                    relative_fire_position = "infront"  # RED
                    color_to_follow = "RED"
                    endDirection = directions.index("up")
                if movement == [0,1]:
                    relative_fire_position = "onleft" #BLUE
                    color_to_follow = "BLUE"
                    endDirection = directions.index("left")
                if movement == [0,-1]:
                    relative_fire_position = "onright" #BLUE
                    color_to_follow = "BLUE"
                    endDirection = directions.index("right")

            # there are only three directions the robot can go once we know where the fire is:
            # forward, left, right
            
            if relative_fire_position == "infront":
                fire_manoeuvre(color_to_follow, fire[2])
                #right_rotation_with_gyro(180) # face the same direction as the one coming in
            if relative_fire_position == "onleft":
                left_rotation_with_gyro(90)
                fire_manoeuvre(color_to_follow, fire[2])
                #left_rotation_with_gyro(90) # face the same direction as the one coming in
            if relative_fire_position == "onright":
                right_rotation_with_gyro(90)
                fire_manoeuvre(color_to_follow, fire[2])
                #right_rotation_with_gyro(90)# face the same direction as the one coming in
            
            fire_list.remove(fire)
            kahoot.stop()
            return endDirection



def main():
    try:
        #fire_manoeuvre("RED", "D")
        wait_ready_sensors()
        #go_to_fire((1,1),"up",[(0,3,'B'),(2,1,'E'),(2,2,'C')])
        #backup()
        #left_rotation_with_gyro(180)
       # PLATFORM_MOTOR.set_position(0)
        #PLATFORM_MOTOR.reset_encoder()
        #time.sleep(0.2)
        PLATFORM_MOTOR.float_motor()
    except KeyboardInterrupt:
        PLATFORM_MOTOR.reset_encoder()
        BP.reset_all()
        


if __name__ == "__main__":
    main()
    BP.reset_all()