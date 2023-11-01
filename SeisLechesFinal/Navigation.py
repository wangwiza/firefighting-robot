
from utils.brick import BP, Motor
import time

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
        print(error)
def right_rotation():
    try:
        time.sleep(2)
        LEFT_MOTOR.set_position_relative(int(-angle*ORIENTTODEG))
        RIGHT_MOTOR.set_position_relative(int(angle*ORIENTTODEG))
    except IOError as error:
        print(error)  

try:
    forward()
    forward()
    forward()
    right_rotation()
    right_rotation()
    forward()
    forward()
    forward()
    left_rotation()
    left_rotation()
    
    
except KeyboardInterrupt:
    BP.reset_all()