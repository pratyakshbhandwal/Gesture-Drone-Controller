import cv2
import mediapipe as mp
import numpy as np
from tensorflow.keras.models import load_model

from drone_controller import DummyDrone
from circle_motion import circle_around_object

GESTURES = ["UP", "DOWN", "LEFT", "RIGHT", "CIRCLE"]

model = load_model("model/gesture_model.h5")

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)

cap = cv2.VideoCapture(0)

drone = DummyDrone()
circle_active = False

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    gesture_detected = False 

    if result.multi_hand_landmarks:
        lm = result.multi_hand_landmarks[0].landmark
        wrist = lm[0]

        data = []
        for p in lm:
            data.extend([
                p.x - wrist.x,
                p.y - wrist.y,
                p.z - wrist.z
            ])

        data = np.array(data).reshape(1, 21, 3, 1)
        pred = model.predict(data, verbose=0)
        gesture = GESTURES[np.argmax(pred)]

        gesture_detected = True


        if gesture == "UP":
            drone.move_up()
            circle_active = False

        elif gesture == "DOWN":
            drone.move_down()
            circle_active = False

        elif gesture == "LEFT":
            drone.move_left()
            circle_active = False

        elif gesture == "RIGHT":
            drone.move_right()
            circle_active = False

        elif gesture == "CIRCLE" and not circle_active:
            circle_active = True
            circle_around_object(drone)

        cv2.putText(frame, gesture, (40, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 2,
                    (0, 0, 255), 3)
        

    if not gesture_detected:
        drone.hold_position()
        circle_active = False
        cv2.putText(frame, "HOLD", (40, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 2,
                    (255, 255, 0), 3)

    cv2.imshow("CNN Gesture Drone Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
