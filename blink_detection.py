import time

class BlinkDetector:

    def __init__(self):

        self.last_blink = None
        self.eye_closed = False

        # EAR calibration parameters
        self.calibration_time = 1.0
        self.start_time = None
        self.ear_values = []

        self.threshold = None

    def start_calibration(self):
        self.start_time = time.time()
        self.ear_values = []
        self.threshold = None
        self.eye_closed = False
        self.last_blink = None

    def update(self, ear):

        now = time.time()

        # EAR Calibration 
        if self.threshold is None:
            self.ear_values.append(ear)

            if now - self.start_time >= self.calibration_time:

                average_ear = sum(self.ear_values) / len(self.ear_values)

                # Eyes are considered closed when EAR drops ~65%
                self.threshold = average_ear * 0.45

                print("EAR calibration complete")
                print("Open EAR:", average_ear)
                print("Blink threshold:", self.threshold)

            return False

        # Blink detection
        blink = False

        # Eye just closed
        if ear < self.threshold and not self.eye_closed:
            self.eye_closed = True

            if self.last_blink:

                elapsed = now - self.last_blink

                if elapsed < 0.6:
                    blink = True
                    self.last_blink = None

                else:
                    self.last_blink = now

            else:
                self.last_blink = now

        # Eye opened again
        elif ear >= self.threshold:
            self.eye_closed = False

        return blink