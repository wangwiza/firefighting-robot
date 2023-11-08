
from utils.brick import BP, Motor
import time
from pathfinding import main

FORWARD_SPEED = 0
LEFT_MOTOR = Motor("A")
RIGHT_MOTOR = Motor("D")
ROTATION_DEGREES = -795.77
POWER_LIMIT = 10
RW = 2.16
RB = (19-0.5)/2 
DISTTODEG = 180/(3.1416*RW)
ORIENTTODEG = RB/RW
dist = 33
angle = 90
speed = 50 #deg/sec

LEFT_MOTOR.set_limits(75)
RIGHT_MOTOR.set_limits(75)



def forward():
    time.sleep(2)
    LEFT_MOTOR.set_position_relative(dist*DISTTODEG)
    RIGHT_MOTOR.set_position_relative(dist*DISTTODEG)
    
def left_rotation():
    try:
        time.sleep(2)
        LEFT_MOTOR.set_position_relative(int(angle*ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(-angle*ORIENTTODEG))
    except IOError as error:
        
def right_rotation():
    try:
        time.sleep(2)
        LEFT_MOTOR.set_position_relative(int(-angle*ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(angle*ORIENTTODEG))
    except IOError as error:

def coordinateConversion():
    #movements = main()
    movements = [(0, 1), (1,0), (0,1), (0,-1), (1, 0)]
    directions = ["up", "down", "left", "right"]
    current_dir = directions.index("up")
    for movement in movements:
        if movement == (0, 1):
            if (current_dir == directions.index("up")):
                right_rotation()
            elif (current_dir == directions.index("down")):
                left_rotation()
            elif (current_dir == directions.index("left")):
                right_rotation()
                right_rotation()
            current_dir = directions.index("right")
            forward()
        elif movement == (1, 0):
            if (current_dir == directions.index("down")):
                left_rotation()
                left_rotation()
            elif (current_dir == directions.index("left")):
                right_rotation()
            elif (current_dir == directions.index("right")):
                left_rotation()
            current_dir = directions.index("up")
            forward() 
            
        elif movement == (0, -1):
            if (current_dir == directions.index("up")):
                left_rotation()
            elif (current_dir == directions.index("down")):
                right_rotation()
            elif (current_dir == directions.index("right")):
                right_rotation()
                right_rotation()
            current_dir = directions.index("left")
            forward() 
        elif movement == (-1, 0):
            if (current_dir == directions.index("up")):
                left_rotation()
                left_rotation()
            elif (current_dir == directions.index("left")):
                left_rotation()
            elif (current_dir == directions.index("right")):
                right_rotation()
            current_dir = directions.index("down")
            forward() 
        else:
            return current_dir

    #for movement in movements:
    #    current_dir = update_direction(current_dir, movement)
    

try:
    coordinateConversion()
    
    
except KeyboardInterrupt:
    BP.reset_all()