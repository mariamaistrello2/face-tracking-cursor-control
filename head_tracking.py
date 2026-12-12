import mediapipe as mp
import numpy as np

class FaceTracker:

    def __init__(self):

        # Initialize MediaPipe Face Mesh, creates ML model to detect face landmarks
        self.mesh = mp.solutions.face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5
        )

        # store the frame dimensions
        self.frame_width = None
        self.frame_height = None
        
        # initialize smoothing variables
        self.filtered_x = None
        self.filtered_y = None

        # MediaPipe Face Mesh eye landmarks
        self.LEFT_EYE = [33, 160, 158, 133, 153, 144]
        self.RIGHT_EYE = [362, 385, 387, 263, 373, 380]
    
    def process(self, frame):

        # detect and store frame dimensions
        if self.frame_width is None:
            self.frame_height, self.frame_width, _ = frame.shape

        # reverse color channels from BGR to RGB (OpenCV to MediaPipe)
        rgb = frame[:, :, ::-1] # (height, width, channels)

        # run the FaceMesh model on the frame and return the detected landmarks
        result = self.mesh.process(rgb)

        if result.multi_face_landmarks:

            return result.multi_face_landmarks[0] 

        return None



    def get_nose_position(self, landmarks):

        # store nose landmark (normalized coordinates [0, 1])
        nose = landmarks.landmark[1]

        # add a smoothing filter to avoid jitters
        alpha = 0.2

        if self.filtered_x is None:
            self.filtered_x = nose.x
            self.filtered_y = nose.y

        else:
            self.filtered_x = (
                alpha * nose.x +
                (1 - alpha) * self.filtered_x
            )

            self.filtered_y = (
                alpha * nose.y +
                (1 - alpha) * self.filtered_y
            )

        return (
            int(self.filtered_x * self.frame_width),
            int(self.filtered_y * self.frame_height)
        )

    def get_eye_ratio(self, landmarks):

        left_eye = []
        right_eye = []

        for index in self.LEFT_EYE:
            point = landmarks.landmark[index]
            left_eye.append(
                [point.x, point.y]
            )

        for index in self.RIGHT_EYE:
            point = landmarks.landmark[index]
            right_eye.append(
                [point.x, point.y]
            )

        left_ear = self.calculate_ear(left_eye)
        right_ear = self.calculate_ear(right_eye)

        return (left_ear + right_ear) / 2
    
    def calculate_ear(self, eye):

        eye = np.array(eye)

        # vertical (Euclidean) distances
        vertical1 = np.linalg.norm(
            eye[1] - eye[5]
        )

        vertical2 = np.linalg.norm(
            eye[2] - eye[4]
        )

        # horizontal (Euclidean) distance
        horizontal = np.linalg.norm(
            eye[0] - eye[3]
        )

        ear = (vertical1 + vertical2) / (2.0 * horizontal)

        return ear