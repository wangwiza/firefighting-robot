from utils.brick import BP, Motor
import time
import math
from line_follower import follow_line_until_fire, follow_line, right_rot, backup, left_rot, follow_line_backwards

PUSH_MOTOR = Motor("B")
PUSH_MOTOR.set_limits(22)
PLATFORM_MOTOR = Motor("C")
PLATFORM_MOTOR.set_limits(20)

color_dict = {"A":0, "B":60, "C":120, "D":180, "E":240, "F":300}
            # BLUE    YELLOW   PURPLE    RED    ORANGE   GREEN

def push():
    #time.sleep(0.1)
    PUSH_MOTOR.set_position_relative(90)

def back():
    #time.sleep(0.1)
    PUSH_MOTOR.set_position_relative(-90)

def wait_for_turning():
    while PLATFORM_MOTOR.get_dps():
        time.sleep(0.1)

# [(1,2,'B'),(3,3,'A'),(0,2,'C')]

def get_fire_types(fire_list: list[tuple]) -> tuple[str]:
    fire_types = (fire_list[0][2], fire_list[1][2], fire_list[2][2])
    print(fire_types)
    return fire_types

def kick_block(fire_type: str) -> None:
    PLATFORM_MOTOR.set_position(color_dict.get(fire_type))
    time.sleep(2)
    PUSH_MOTOR.set_position_relative(-90)
    time.sleep(1)
    PUSH_MOTOR.set_position_relative(90)
    time.sleep(1)
    PLATFORM_MOTOR.set_position(0)
    #back()

def fire_manoeuvre(color_to_follow: str, fire_type: str) -> None:
    print("do the thing")
    follow_line_until_fire(color_to_follow)
    kick_block(fire_type)
    #backup()
    follow_line_backwards(color_to_follow)
    #right_rot(180)
    follow_line(color_to_follow)



def go_to_fire(current_coord: tuple[int, int], current_dir: str, fire_list: list[tuple]) -> None:
    for fire in fire_list:
        if math.sqrt((fire[0]-current_coord[0])**2 + (fire[1]-current_coord[1])**2) == 1:
            y = fire[0] - current_coord[0]
            x = fire[1] - current_coord[1]
            movement = [y, x]
            print(current_dir)
            if current_dir == "right":
                if movement == [0,1]:
                    relative_fire_position = "infront" #BLUE
                    color_to_follow = "BLUE"
                if movement == [1,0]:
                    relative_fire_position = "onleft" #RED
                    color_to_follow = "RED"
                if movement == [-1,0]:
                    relative_fire_position = "onright" #RED
                    color_to_follow = "RED"
            if current_dir == "left":
                if movement == [0,-1]:
                    relative_fire_position = "infront" #BLUE
                    color_to_follow = "BLUE"
                if movement == [-1,0]:
                    relative_fire_position = "onleft" #RED
                    color_to_follow = "RED"
                if movement == [1,0]:
                    relative_fire_position = "onright" #RED
                    color_to_follow = "RED"
            if current_dir == "up":
                if movement == [1,0]:
                    relative_fire_position = "infront" #RED
                    color_to_follow = "RED"
                if movement == [0,-1]:
                    relative_fire_position = "onleft" #BLUE
                    color_to_follow = "BLUE"
                if movement == [0,1]:
                    relative_fire_position = "onright" #BLUE
                    color_to_follow = "BLUE"
            if current_dir == "down":
                if movement == [-1,0]:
                    relative_fire_position = "infront" #RED
                    color_to_follow = "RED"
                if movement == [0,1]:
                    relative_fire_position = "onleft" #BLUE
                    color_to_follow = "BLUE"
                if movement == [0,-1]:
                    relative_fire_position = "onright" #BLUE
                    color_to_follow = "BLUE"
            print(relative_fire_position)

            if relative_fire_position == "infront":
                print("fire in front, following " + color_to_follow + "line")
                fire_manoeuvre(color_to_follow, fire[2])
                right_rot(180) # face the same direction as the one coming in
            if relative_fire_position == "onleft":
                print("fire on the left, following " + color_to_follow + "line")
                left_rot(90)
                fire_manoeuvre(color_to_follow, fire[2])
                left_rot(90) # face the same direction as the one coming in
            if relative_fire_position == "onright":
                print("fire on the right, following " + color_to_follow + "line")
                right_rot(90)
                fire_manoeuvre(color_to_follow, fire[2])
                right_rot(90) # face the same direction as the one coming in
            fire_list.remove(fire)
            break



#def main():
    #try:
        #fire_manoeuvre("RED", "D")
        #go_to_fire((1,1),"left",[(0,3,'B'),(2,1,'A'),(2,2,'C')])
        #backup()
       

    #except KeyboardInterrupt:
        #BP.reset_all()


#if __name__ == "__main__":
    #main()