
from utils.brick import BP, Motor
import time

FORWARD_SPEED = 0
LEFT_MOTOR = Motor("D")
RIGHT_MOTOR = Motor("A")
ROTATION_DEGREES = -795.77
POWER_LIMIT = 25
speed = 50 #deg/sec
def forward():
    LEFT_MOTOR.set_position_relative(ROTATION_DEGREES)
    RIGHT_MOTOR.set_position_relative(ROTATION_DEGREES)
    
def left_rotation():
    try:
        LEFT_MOTOR.set_position_relative(390)
        RIGHT_MOTOR.set_position_relative(-390)
    except IOError as error:
        print(error)
def right_rotation():
    try:
        LEFT_MOTOR.set_position_relative(-390)
        RIGHT_MOTOR.set_position_relative(390)
    except IOError as error:
        print(error)  

try:
    right_rotation()
    
    
    
except KeyboardInterrupt:
    BP.reset_all()