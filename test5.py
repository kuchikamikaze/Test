import cv2
import mediapipe as mp
import time

# Inisialisasi MediaPipe Hand
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# Kamera
cap = cv2.VideoCapture(0)

photo_taken = False  # agar tidak memotret berkali-kali

def count_fingers(hand_landmarks):
    fingers = []

    # Jempol (horizontal)
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # 4 jari lainnya (vertikal)
    tips = [8, 12, 16, 20]
    for tip in tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            finger_count = count_fingers(hand_landmarks)

            cv2.putText(
                frame,
                f'Fingers: {finger_count}',
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            # Jika 2 jari terangkat → ambil foto
            if finger_count == 2 and not photo_taken:
                filename = f"foto_{int(time.time())}.jpg"
                cv2.imwrite(filename, frame)
                print(f"Foto disimpan: {filename}")
                photo_taken = True

            # Reset jika tangan diturunkan
            if finger_count != 2:
                photo_taken = False

    cv2.imshow("Hand Gesture Camera", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
