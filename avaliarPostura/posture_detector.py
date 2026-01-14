import cv2
import mediapipe as mp
from angle_utils import calculate_angle, vertical_reference
from alerts import evaluate_posture

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils


class PostureDetector:
    def __init__(self):
        self.pose = mp_pose.Pose(
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )

    def process(self, frame):
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.pose.process(image_rgb)

        status_text = "Postura OK"
        color = (0, 255, 0)
        adjustment = ""

        if results.pose_landmarks:
            lm = results.pose_landmarks.landmark

            shoulder = [lm[mp_pose.PoseLandmark.LEFT_SHOULDER].x,
                        lm[mp_pose.PoseLandmark.LEFT_SHOULDER].y]

            hip = [lm[mp_pose.PoseLandmark.LEFT_HIP].x,
                   lm[mp_pose.PoseLandmark.LEFT_HIP].y]

            ear = [lm[mp_pose.PoseLandmark.LEFT_EAR].x,
                   lm[mp_pose.PoseLandmark.LEFT_EAR].y]

            shoulder_r = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER].y
            shoulder_l = lm[mp_pose.PoseLandmark.LEFT_SHOULDER].y

            neck_angle = calculate_angle(
                ear,
                shoulder,
                vertical_reference(shoulder)
            )

            torso_angle = calculate_angle(
                shoulder,
                hip,
                vertical_reference(hip)
            )

            shoulder_diff = abs(shoulder_r - shoulder_l)

            is_ok, issues = evaluate_posture(
                neck_angle,
                torso_angle,
                shoulder_diff
            )

            if not is_ok:
                status_text = "PESSIMA POSTURA"
                color = (0, 0, 255)


            mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

            if adjustment:
                cv2.putText(frame, f"Ajuste: {adjustment}",
                            (20, 150), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 3)

        return frame, status_text, color
