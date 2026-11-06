import servo
import stepper


def move(x, y):

    # Horizontal movement
    if x > 60:
        stepper.right_fast(30)

    elif x < -60:
        stepper.left_fast(30)

    elif x > 15:
        stepper.right_slow(5)

    elif x < -15:
        stepper.left_slow(5)

    # Vertical movement
    if y > 15:
        servo.down()

    elif y < -15:
        servo.up()


def center():
    servo.center()


def stop():
    servo.stop()
    stepper.stop()
