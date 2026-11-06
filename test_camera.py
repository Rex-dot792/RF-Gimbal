import camera

try:
    while True:
        x, y = camera.detect()

        if x is not None:
            print("X:", x, "Y:", y)

        else:
            print("Target not found")

except KeyboardInterrupt:
    pass

finally:
    camera.stop()
