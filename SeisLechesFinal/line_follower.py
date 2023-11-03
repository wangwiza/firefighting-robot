from utils.brick import BP, wait_ready_sensors, EV3ColorSensor, Motor
import time

RIGHT_MOTOR = Motor("A")
LEFT_MOTOR = Motor("D")
RIGHT_CS = EV3ColorSensor(1)
LEFT_CS = EV3ColorSensor(4)


def main():
    print("in main")
    BP.reset_all()

if __name__ == "__main__":
    main()