import cv2
import numpy as np
import time

LogiC270 = cv2.VideoCapture(0)

# Green color detection range (HSV)
#LowerGreen = np.array([40, 80, 80])
#UpperGreen = np.array([85, 255, 255])
LowerYellow = np.array([20, 80, 100])
UpperYellow = np.array([35, 255, 255])

# Display parameters
FONT = cv2.FONT_HERSHEY_SIMPLEX
RED = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 0, 0)
WHITE = (255, 255, 255)

t1 = time.time()


def detect():
    """Detect the target and return X and Y errors."""
    global t1

    success, C270img = LogiC270.read()

    if not success:
        return None, None

    # Image dimensions
    ImgH2, ImgW2 = C270img.shape[:2]
    ImgH, ImgW = ImgH2 // 2, ImgW2 // 2
    ImgDim = (ImgW, ImgH)

    HalfImg = cv2.resize(C270img, ImgDim,
                         interpolation=cv2.INTER_AREA)

    # Create four-window display
    EntireImg = np.zeros((ImgH*2, ImgW*2, 3),
                         dtype=np.uint8)

    # Window 1: Original image
    EntireImg[:ImgH, :ImgW] = HalfImg

    # Convert image to HSV and filter yellow
    BlurImg = cv2.GaussianBlur(HalfImg, (3, 3), 0)
    HSVImg = cv2.cvtColor(BlurImg, cv2.COLOR_BGR2HSV)
    Mask = cv2.inRange(HSVImg, LowerYellow, UpperYellow)

    # Window 2: Color mask
    EntireImg[:ImgH, ImgW:] = cv2.cvtColor(
        Mask, cv2.COLOR_GRAY2BGR)

    # Window 3: Filtered image
    FilteredImg = cv2.bitwise_and(
        HalfImg, HalfImg, mask=Mask)

    EntireImg[ImgH:, :ImgW] = FilteredImg

    # Find detected objects
    contours, _ = cv2.findContours(
        Mask, cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE)

    TrackingImg = HalfImg.copy()

    # Center of camera image
    CenterX = ImgW // 2
    CenterY = ImgH // 2

    XError = None
    YError = None

    if contours:

        # Select largest yellow object
        target = max(contours, key=cv2.contourArea)

        if cv2.contourArea(target) > 125:

            x, y, w, h = cv2.boundingRect(target)

            # Center of detected object
            TargetX = x + w // 2
            TargetY = y + h // 2

            # Distance from center
            XError = TargetX - CenterX
            YError = TargetY - CenterY

            # Draw target box and center
            cv2.rectangle(TrackingImg, (x, y),
                          (x+w, y+h), GREEN, 2)

            cv2.circle(TrackingImg,
                       (TargetX, TargetY), 4, GREEN, -1)

            cv2.line(TrackingImg,
                     (CenterX, CenterY),
                     (TargetX, TargetY), GREEN, 2)

    # Draw camera crosshairs
    cv2.line(TrackingImg, (CenterX, 0),
             (CenterX, ImgH-1), RED, 1)

    cv2.line(TrackingImg, (0, CenterY),
             (ImgW-1, CenterY), RED, 1)

    cv2.rectangle(TrackingImg,
             (CenterX-15, CenterY-15),
             (CenterX+15, CenterY+15),
             WHITE, 1)

    # Window 4: Tracking image
    EntireImg[ImgH:, ImgW:] = TrackingImg

    # Label each window
    cv2.putText(EntireImg, "Original",
                (10, 25), FONT, .6, RED, 2)

    cv2.putText(EntireImg, "Color Mask",
                (ImgW+10, 25), FONT, .6, WHITE, 2)

    cv2.putText(EntireImg, "Filtered",
                (10, ImgH+25), FONT, .6, WHITE, 2)

    cv2.putText(EntireImg, "Tracking",
                (ImgW+10, ImgH+25), FONT, .6, RED, 2)

    # Display tracking errors
    if XError is not None:
        status = f"X: {XError} Y: {YError}"
    else:
        status = "Target not found"

    cv2.putText(EntireImg, status,
                (ImgW+10, ImgH+50),
                FONT, .5, WHITE, 1)

    # Calculate FPS
    t2 = time.time()
    FPS = 1 / max(t2-t1, 0.000001)
    t1 = t2

    cv2.putText(EntireImg, f"{FPS:.1f} FPS",
                (10, ImgH-10), FONT, .5, WHITE, 1)

    # Display image
    cv2.imshow("Gimbal Tracking", EntireImg)
    cv2.waitKey(1)

    return XError, YError


def stop():
    """Release camera and close windows."""
    LogiC270.release()
    cv2.destroyAllWindows()
