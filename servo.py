from gpiozero import AngularServo
from time import sleep

servo = AngularServo(18, min_angle=0,max_angle=180, initial_angle=90,
                     min_pulse_width=0.0005, max_pulse_width=0.0025)


def up(step=5):
    global angle

    angle = min(170, angle + step)
    servo.angle = angle
    sleep(.3)
    servo.detach()


def down(step=5):
    global angle

    angle = max(10, angle - step)
    servo.angle = angle
    sleep(.3)
    servo.detach()


def center():
    global angle

    angle = 90
    servo.angle = angle
    sleep(.5)
    servo.detach()


def get_angle():
    return angle


def stop():
    servo.detach()
