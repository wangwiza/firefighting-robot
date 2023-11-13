from utils.brick import BP, Motor
import time
from line_follower import follow_line_until_fire, follow_line, right_rotation, backup, left_rotation

PUSH_MOTOR = Motor("B")
PUSH_MOTOR.set_limits(22)
PLATFORM_MOTOR = Motor("C")
PLATFORM_MOTOR.set_limits(20)

color_dict = {"A":0, "B":60, "C":120, "D":180, "E":240, "F":300}
            # BLUE    YELLOW   PURPLE    RED    ORANGE   GREEN

def push():
    time.sleep(0.1)
    PUSH_MOTOR.set_position_relative(90)

def back():
    time.sleep(0.1)
    PUSH_MOTOR.set_position_relative(-90)

def wait_for_turning():
    while PLATFORM_MOTOR.get_dps():
        time.sleep(0.1)

# ((1,2,'B'),(3,3,'A'),(0,2,'C'))

def get_fire_types(fire_list: list[tuple]) -> tuple(str):
    fire_types = (fire_list[0][2], fire_list[1][2], fire_list[2][2])
    return fire_types

def kick_block(fire_type: str) -> None:
    PLATFORM_MOTOR.set_position(color_dict.get(fire_type))
    wait_for_turning()
    push()
    time.sleep(0.1)
    back()

def fire_manoeuvre(color_to_follow: str, fire_type: str) -> None:
    follow_line_until_fire(color_to_follow)
    kick_block(fire_type)
    backup()
    right_rotation(180)
    follow_line(color_to_follow)



def go_to_fire(current_coord: tuple(int, int), current_dir: str, fire_list: list[tuple]) -> None:
    for fire in fire_list:
        if (fire[0]-current_coord[0])**2 + (fire[1]-current_coord[1])**2 == 1:
            y = fire[0] - current_coord[0]
            x = fire[1] - current_coord[1]
            movement = [y, x]

            if current_dir == "right":
                if movement == [0,1]:
                    relative_fire_position = "infront"
                if movement == [1,0]:
                    relative_fire_position = "onleft"
                if movement == [-1,0]:
                    relative_fire_position = "onright"
            if current_dir == "left":
                if movement == [0,-1]:
                    relative_fire_position = "infront"
                if movement == [-1,0]:
                    relative_fire_position = "onleft"
                if movement == [1,0]:
                    relative_fire_position = "onright"
            if current_dir == "up":
                if movement == [1,0]:
                    relative_fire_position = "infront"
                if movement == [0,-1]:
                    relative_fire_position = "onleft"
                if movement == [0,1]:
                    relative_fire_position = "onright"
            if current_dir == "down":
                if movement == [-1,0]:
                    relative_fire_position = "infront"
                if movement == [0,1]:
                    relative_fire_position = "onleft"
                if movement == [0,-1]:
                    relative_fire_position = "onright"


            if relative_fire_position == "infront":
                fire_manoeuvre("BLUE", fire[2])
                right_rotation(180) # face the same direction as the one coming in
            if relative_fire_position == "onleft":
                left_rotation(90)
                fire_manoeuvre("RED", fire[2])
                left_rotation(90)
            if relative_fire_position == "onright":
                right_rotation(90) # face the same direction as the one coming in
                fire_manoeuvre("RED", fire[2])
                right_rotation(90) # face the same direction as the one coming in
            fire_list.pop(fire)
            break



def main():
    try:
          pass  
            
            
    except KeyboardInterrupt:
        pass
    finally:
        #BP.reset_all()
        exit()

if __name__ == "__main__":
    main()