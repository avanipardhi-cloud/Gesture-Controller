from OpenAI import OpenAI
clint=OpenAI()
response= client.responses.create(
    input="In one sentance, What is open AI?",
    model="gpt-5"
)
print(response.output_text)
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
#include<stdio.h>
#include<stdio.h>

int main()
{
    printf("Gesture Controlled and AI Mouse Started! \n"):
}