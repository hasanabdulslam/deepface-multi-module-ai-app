from __future__ import annotations
import cv2
from dataclasses import dataclass
from cvzone.HandTrackingModule import HandDetector

@dataclass
class Button:
    x: int
    y: int
    w: int
    h: int
    value: str

    def draw(self, img):
        cv2.rectangle(img, (self.x, self.y), (self.x + self.w, self.y + self.h), (225, 225, 225), cv2.FILLED)
        cv2.rectangle(img, (self.x, self.y), (self.x + self.w, self.y + self.h), (50, 50, 50), 3)
        cv2.putText(img, self.value, (self.x + 28, self.y + 68), cv2.FONT_HERSHEY_PLAIN, 2.8, (50, 50, 50), 2)

    def hit(self, px: int, py: int) -> bool:
        return self.x < px < self.x + self.w and self.y < py < self.y + self.h

def build_buttons():
    values = [['7','8','9','*'], ['4','5','6','-'], ['1','2','3','+'], ['0','/','.','=']]
    buttons = []
    for row in range(4):
        for col in range(4):
            buttons.append(Button(800 + col*100, 150 + row*100, 100, 100, values[row][col]))
    buttons.append(Button(800, 550, 200, 100, 'C'))
    buttons.append(Button(1000, 550, 200, 100, 'Q'))
    return buttons

def run_gesture_calculator(camera_index: int = 0):
    buttons = build_buttons()
    equation = ""
    delay = 0
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera.")
    detector = HandDetector(detectionCon=0.8, maxHands=1)

    while True:
        ok, img = cap.read()
        if not ok:
            break
        img = cv2.flip(img, 1)
        hands, img = detector.findHands(img)

        cv2.rectangle(img, (800, 70), (1200, 170), (225, 225, 225), cv2.FILLED)
        cv2.rectangle(img, (800, 70), (1200, 170), (50, 50, 50), 3)

        for b in buttons:
            b.draw(img)

        if hands:
            lm_list = hands[0]["lmList"]
            if len(lm_list) > 12:
                length, _, img = detector.findDistance(lm_list[8][:2], lm_list[12][:2], img)
                x, y = lm_list[8][:2]

                if length < 50 and delay == 0:
                    for b in buttons:
                        if b.hit(x, y):
                            if b.value == "C":
                                equation = ""
                            elif b.value == "Q":
                                cap.release()
                                cv2.destroyAllWindows()
                                return
                            elif b.value == "=":
                                try:
                                    equation = str(eval(equation))
                                except Exception:
                                    equation = "Error"
                            else:
                                equation += b.value
                            delay = 1
                            break

        if delay:
            delay += 1
            if delay > 10:
                delay = 0

        cv2.putText(img, equation, (810, 130), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 3)
        cv2.imshow("Gesture Calculator", img)

        key = cv2.waitKey(1)
        if key == ord("q"):
            break
        if key == ord("c"):
            equation = ""

    cap.release()
    cv2.destroyAllWindows()
