import simpleaudio as sa


def main():
    try:
        wave = sa.WaveObject.from_wave_file("music/mario_complete.wav")
        play_obj = wave.play()
        play_obj.wait_done()
    except Exception as e:
        print(e)
    finally:
        exit()



if __name__ == "__main__":
    main()
