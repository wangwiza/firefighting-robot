from utils import sound
from utils.brick import EV3UltrasonicSensor, TouchSensor, wait_ready_sensors
from utils.reset_brick import bp_reset_brick
import time

FLUTE_US = EV3UltrasonicSensor(1)
FLUTE_SAMPLE_RATE = 0.1
EMERGENCY_STOP = TouchSensor(2)
FLUTE_SOUND = sound.Sound(duration=9999999999999999999999999999, pitch=0, volume=50)
DIST_TO_PITCH = {0: 0, 10: "C4", 20: "E4", 30: "G4", 40: "C5", 50: "E5", 60: "G5"}

# wait_ready_sensors()
print("Done initializing code")


try:
    FLUTE_SOUND.play()
    while True:
        if EMERGENCY_STOP.is_pressed():
            break
        dist = FLUTE_US.get_value()
        if dist == 0:
            continue
        rounded_dist = round(dist, -1)
        if rounded_dist in DIST_TO_PITCH:
            pitch = DIST_TO_PITCH[rounded_dist]
            FLUTE_SOUND.set_pitch(pitch)
        else:
            FLUTE_SOUND.set_pitch(0)
        FLUTE_SOUND.update_audio(overwrite=False)
        time.sleep(FLUTE_SAMPLE_RATE)

except KeyboardInterrupt:
    pass
finally:
    bp_reset_brick()
    exit()
