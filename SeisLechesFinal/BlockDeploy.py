from utils.brick import BP, Motor
import time


PUSH_MOTOR = Motor("B")
#wait_ready_sensors()
#PUSH_MOTOR.set_limits(20)
try:
    PUSH_MOTOR.set_position_relative(-90)
    time.sleep(2)
    PUSH_MOTOR.set_position_relative(90)
    
    
    
    
    
    
    
except KeyboardInterrupt:
    pass
finally:
    #BP.reset_all()
    exit()