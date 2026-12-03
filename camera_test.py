
import cv2
import mediapipe as mp
import pyautogui
import math

screen_width, screen_height = pyautogui.size()

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

left_pressed = False
right_pressed = False
previous_scroll_y = None

print("Gesture Controlled Mouse Started!")

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame, hand, mp_hands.HAND_CONNECTIONS
            )

            lm = hand.landmark

            # Check which fingers are up
            index_up = lm[8].y < lm[6].y
            middle_up = lm[12].y < lm[10].y
            ring_up = lm[16].y < lm[14].y
            pinky_up = lm[20].y < lm[18].y

            # Detect fist
            fist = not (index_up or middle_up or ring_up or pinky_up)

            # Detect scrolling gesture
            scroll_mode = (
                index_up and middle_up
                and not ring_up and not pinky_up
            )

            if fist:

                previous_scroll_y = None
                left_pressed = False
                right_pressed = False

                cv2.putText(
                    frame, "MOUSE PAUSED",
                    (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 0, 255), 2
                )

            elif scroll_mode:

                current_y = (lm[8].y + lm[12].y) / 2

                if previous_scroll_y is not None:

                    amount = int(
                        (previous_scroll_y - current_y) * 800
                    )

                    amount = max(-5, min(5, amount))

                    if amount != 0:
                        pyautogui.scroll(amount)

                previous_scroll_y = current_y
                left_pressed = False
                right_pressed = False

                cv2.putText(
                    frame, "SCROLL MODE",
                    (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2
                )

            else:

                previous_scroll_y = None

                # Move mouse
                x = int(lm[8].x * screen_width)
                y = int(lm[8].y * screen_height)

                pyautogui.moveTo(x, y)

                # Calculate pinch distances
                left_distance = math.hypot(
                    lm[4].x - lm[8].x,
                    lm[4].y - lm[8].y
                )

                right_distance = math.hypot(
                    lm[4].x - lm[12].x,
                    lm[4].y - lm[12].y
                )

                # Left click
                left_now = left_distance < 0.045

                if left_now and not left_pressed:
                    pyautogui.click()

                left_pressed = left_now

                # Right click
                right_now = right_distance < 0.045

                if right_now and not right_pressed:
                    pyautogui.rightClick()

                right_pressed = right_now

    else:
        previous_scroll_y = None
        left_pressed = False
        right_pressed = False

    cv2.imshow("Gesture Controlled Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()
