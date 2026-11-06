from gpiozero import OutputDevice
from time import sleep

IN1 = OutputDevice(17)
IN2 = OutputDevice(27)
IN3 = OutputDevice(22)
IN4 = OutputDevice(23)

pins = [IN1, IN2, IN3, IN4]

sequence = [
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [0, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1],
    [1, 0, 0, 1]
]

position = 0

fast = 0.002
slow = 0.005


def move(direction, steps, delay):
    """Move the stepper in the specified direction."""
    global position

    for i in range(steps):
        position = (position + direction) % 8

        for j in range(4):
            pins[j].value = sequence[position][j]

        sleep(delay)


def right_fast(steps=60):
    """Rotate right quickly."""
    move(-1, steps, fast)


def left_fast(steps=60):
    """Rotate left quickly."""
    move(1, steps, fast)


def right_slow(steps=10):
    """Rotate right slowly."""
    move(-1, steps, slow)


def left_slow(steps=10):
    """Rotate left slowly."""
    move(1, steps, slow)


def stop():
    """De-energize all motor coils."""
    for pin in pins:
        pin.off()
