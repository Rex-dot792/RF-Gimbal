import cv2
import servo
import stepper

cam = cv2.VideoCapture(0)

x = 0
servo.center()

try:
    while True:

        success, frame = cam.read()

        if not success:
            break

        cv2.imshow("Manual Control", frame)

        key = cv2.waitKeyEx(50)

        if key == 65362 or key == ord("w"):
            servo.up()

        elif key == 65364 or key == ord("s"):
            servo.down()

        elif key == 65361 or key == ord("a"):
            stepper.left_slow()
            x -= 10

        elif key == 65363 or key == ord("d"):
            stepper.right_slow()
            x += 10

        elif key == ord("c"):
            servo.center()

        elif key == ord("q"):
            break

        else:
            continue

        print(f"X: {x} steps | Y: {servo.get_angle()} degrees")

finally:
    servo.stop()
    stepper.stop()
    cam.release()
    cv2.destroyAllWindows()
