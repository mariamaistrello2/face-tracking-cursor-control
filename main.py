from head_tracking import FaceTracker
from mouse_control import MouseController
from blink_detection import BlinkDetector
import cv2


def main():

    camera = cv2.VideoCapture(0) # creates a camera object
    if not camera.isOpened():
        print("Failed to open camera.")
        return
    
    face_tracker = FaceTracker()
    mouse = MouseController()
    blink = BlinkDetector()

    control_enabled = False

    try:

        while True:

            ret, frame = camera.read()
            frame = cv2.flip(frame, 1)  # flipping the camera to make the movement correspond to the real one

            # if no camera is detected, break the loop
            if not ret:
                print("No camera detected.")
                break

            landmarks = face_tracker.process(frame)

            if landmarks:

                # Only move mouse when activated
                if control_enabled:

                    # mouse movement
                    nose = face_tracker.get_nose_position(landmarks)
                    mouse.move(nose)

                    # blink detection
                    eye_ratio = face_tracker.get_eye_ratio(landmarks)
                    if blink.update(eye_ratio):
                        mouse.click()

                    # draw zones on the camera screen
                    cx, cy = mouse.center
                    nx, ny = nose

                    # central circle - dead zone indicator
                    cv2.circle(
                        frame,
                        (int(cx), int(cy)),
                        20,
                        (0,255,0),
                        2
                    )

                    # nose point
                    cv2.circle(
                        frame,
                        (int(nx), int(ny)),
                        5,
                        (255,0,0),
                        -1
                    )

                    # change color based on velocity
                    distance = ((nx-cx)**2 + (ny-cy)**2)**0.5
                    zone = mouse.get_zone(distance)

                    if zone == "deadzone":
                        color = (0,255,0)

                    elif zone == "precision":
                        color = (0,255,255)

                    else:
                        color = (0,0,255)
                    
                    # external circle
                    cv2.circle(
                        frame,
                        (int(cx), int(cy)),
                        int(distance),
                        color,
                        2
                    )


            # Display status
            if control_enabled:
                cv2.putText(
                    frame,
                    "CONTROL: ON",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2
                )

            else:
                cv2.putText(
                    frame,
                    "CONTROL: OFF - Press SPACE",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,0,255),
                    2
                )

            # create the camera window
            cv2.imshow("Head Mouse", frame)

            key = cv2.waitKey(1)

            # ESC exits
            if key == 27:
                break

            # SPACE toggles control
            if key == 32:

                control_enabled = not control_enabled

                if control_enabled and landmarks:
                    nose = face_tracker.get_nose_position(landmarks)
                    mouse.set_center(nose)
                    blink.start_calibration()

                    print("Center calibrated:", nose)
    
                print("Mouse control:", control_enabled)

    finally:
        camera.release()
        cv2.destroyAllWindows()



if __name__ == "__main__":
    main()