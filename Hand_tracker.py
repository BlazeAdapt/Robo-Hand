import cv2
import mediapipe as mp
import serial
import time

esp = serial.Serial("COM8", 115200, timeout=0.1)
time.sleep(2)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)
cap = cv2.VideoCapture(0)
SEND_INTERVAL = 0.1  # 10 times per second
last_send = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)
    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        coordinates = []
        for landmark in hand.landmark:
            coordinates.append([
                landmark.x,
                landmark.y,
                landmark.z
            ])
        current_time = time.time()
        scale=((coordinates[0][0]-coordinates[5][0])**2 + (coordinates[5][1]-coordinates[0][1])**2)**0.5
        index= 1.2* (coordinates[5][1]-coordinates[8][1]) / scale
        if(coordinates[8][1]>coordinates[5][1]):
            index=0
        middle = (coordinates[9][1]-coordinates[12][1]) / scale
        if (coordinates[12][1] > coordinates[9][1]):
            middle = 0
        ring = (coordinates[13][1]-coordinates[16][1]) / scale
        if (coordinates[16][1] > coordinates[13][1]):
            ring = 0
        little = 1.7*(coordinates[17][1]-coordinates[20][1]) / scale
        if (coordinates[20][1] > coordinates[17][1]):
            little = 0
        thumb = 1.9*(coordinates[1][0]-coordinates[4][0]) / scale
        if (coordinates[4][0] > coordinates[1][0]):
            thumb = 0
        print([thumb,index,middle,ring,little])
        if current_time - last_send >= SEND_INTERVAL:
            packet = ",".join([str(thumb),str(index),str(middle),str(ring),str(little)]) + "\n"
            esp.write(packet.encode("utf-8"))
            last_send = current_time

        mp.solutions.drawing_utils.draw_landmarks(
            frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )
    cv2.imshow("Hand Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
hands.close()
esp.close()
cv2.destroyAllWindows()
