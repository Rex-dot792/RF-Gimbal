from gpiozero import LED

red = LED(5)
yellow = LED(6)
green = LED(13)


def off():
    red.off()
    yellow.off()
    green.off()


def no_target():
    if not red.is_lit:
        print("NO TARGET")

    off()
    red.on()


def off_target():
    if not yellow.is_lit:
        print("OFF TARGET")

    off()
    yellow.on()


def on_target():
    if not green.is_lit:
        print("ON TARGET")

    off()
    green.on()
