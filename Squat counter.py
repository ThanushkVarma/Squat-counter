import cv2
import mediapipe as mp
cap = cv2.VideoCapture(0)
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
pose = mp_pose.Pose()
cap = cv2.VideoCapture(0)
squat_count = 0
stage = None
def get_angle(a, b, c):
    import numpy as np
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)
    radians = np.arccos(
        np.dot(a-b, c-b) / (np.linalg.norm(a-b) * np.linalg.norm(c-b))
    )
    return np.degrees(radians)
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(image)
    if results.pose_landmarks:
        landmarks = results.pose_landmarks.landmark
        # Get coordinates for hip, knee, and ankle
        hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,
               landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]
        knee = [landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x,
                landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y]
        ankle = [landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x,
                 landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]
        angle = get_angle(hip, knee, ankle)
        # Squat logic: check angle
        if angle > 160:
            stage = "up"
        if angle < 90 and stage == "up":
            stage = "down"
            squat_count += 1
            if squat_count >= 10:
                break
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POS
E_CONNECTIONS)
        cv2.putText(frame, f"Squats: {squat_count}", (30, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    cv2.imshow('AI Gym Fitness Trainer', frame)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()