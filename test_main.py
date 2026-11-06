import servo
import stepper
import camera
import status
from time import sleep

servo.center()

try:
    while True:

        x, y = camera.detect()

        # No target detected
        if x is None:
            status.no_target()

        else:

            # Horizontal tracking
            if x > 60:
                stepper.right_fast()

            elif x < -60:
                stepper.left_fast()

            elif x > 15:
                stepper.right_slow()

            elif x < -15:
                stepper.left_slow()

            # Vertical tracking
            if y > 15:
                servo.down()

            elif y < -15:
                servo.up()

            # Target status
            if abs(x) <= 15 and abs(y) <= 15:
                status.on_target()

            else:
                status.off_target()

        sleep(.05)

except KeyboardInterrupt:
    print("Test stopped")

finally:
    servo.stop()
    stepper.stop()
    camera.stop()
    status.off()
