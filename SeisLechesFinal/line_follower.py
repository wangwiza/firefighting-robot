from utils.brick import BP, wait_ready_sensors, EV3ColorSensor, Motor
import color_detection as colo
import time

RIGHT_MOTOR = Motor("A")
LEFT_MOTOR = Motor("D")
RIGHT_CS = EV3ColorSensor(1)
LEFT_CS = EV3ColorSensor(4)


wait_ready_sensors()



def main():
    print("in main")
    try:
        while True:
            right_color = colo.identify_color(RIGHT_CS.get_rgb(), colo.CS21_COLORS)
            left_color = colo.identify_color(LEFT_CS.get_rgb(), colo.CS22_COLORS)
            print((left_color, right_color))
            # TODO: finish line following
            
    except:
        pass
    finally:
        BP.reset_all()
        exit()

if __name__ == "__main__":
    main()