import servo
import stepper
import camera
import status
from time import sleep

servo.center()

try:
    while True:

        # RF input (temporary placeholder)
        rf_found = True

        # Camera input
        x, y = camera.detect()

        if not rf_found:
            status.no_target()

            # RF search goes here

        elif x is None:
            status.off_target()

            # RF tracking goes here

        else:

            # Horizontal movement
            if x > 60:
                stepper.right_fast()

            elif x < -60:
                stepper.left_fast()

            elif x > 15:
                stepper.right_slow()

            elif x < -15:
                stepper.left_slow()

            # Vertical movement
            if y > 15:
                servo.down()

            elif y < -15:
                servo.up()

            # LED status
            if abs(x) <= 15 and abs(y) <= 15:
                status.on_target()

            else:
                status.off_target()

        sleep(.05)

except KeyboardInterrupt:
    print("Program stopped")

finally:
    servo.stop()
    stepper.stop()
    camera.stop()
    status.off()
