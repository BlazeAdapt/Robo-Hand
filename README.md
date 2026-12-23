
<div align="center">

# Bionic Hand

**A 3D-printed robotic hand that copies your hand, live, through a webcam.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=for-the-badge&logo=espressif&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=mediapipe&logoColor=white)

![Demo GIF](./demo.gif)

<sub>Click to watch it move</sub>

[How it works](#how-it-works) · [Build it](#build-it) · [Run it](#run-it) · [What's next](#whats-next)

</div>

---

Curl a finger in front of the camera and the robot curls the same one. There's no glove to wear and no sensors on your hand.

Each finger runs on a single servo. A four-bar linkage inside it bends the joints together, so the whole hand needs five motors instead of one for every joint. That keeps it cheaper and simpler to wire. The linkage pins are printed as part of the links too, so there are no separate metal pins to track down.

## How it works

```text
┌─────────┐    ┌────────────────────┐            ┌─────────┐    ┌──────────┐
│ Webcam  │───▶│       Python       │───────────▶│  ESP32  │───▶│ 5 servos │
│         │    │ OpenCV + MediaPipe │ USB serial │         │    │          │
└─────────┘    └────────────────────┘   ~10 Hz   └─────────┘    └──────────┘
 sees your      turns it into one                 turns values   move the
 hand           value per finger                  into angles    fingers
```

**On the computer**, OpenCV grabs webcam frames and MediaPipe finds the landmarks on your hand. The script turns those into one number per finger. Each number is measured relative to the size of your hand, so tracking stays more consistent as you move closer to or away from the camera.

**On the ESP32**, the firmware reads the five comma-separated values, maps each one to a servo angle, and moves the fingers.

## Build it

### Parts

| Part | Qty |
|:---|:---:|
| ESP32 | 1 |
| Servo motors | 5 |
| Webcam | 1 |
| External 5V supply for the servos | 1 |
| 3D-printed parts | see [`cad files`](cad%20files) |
| Connecting wires | a handful |

### Wiring

| Finger | Thumb | Index | Middle | Ring | Little |
|:---|:---:|:---:|:---:|:---:|:---:|
| **GPIO** | 23 | 21 | 19 | 22 | 18 |

The servo pulse range is 500–2400 µs.

> [!WARNING]
> Don't power all five servos from the ESP32's 5V or 3.3V pins. Use an external 5V supply rated for your servos, and connect its GND to the ESP32's GND.

## Run it

**1. Get the code**

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
pip install opencv-python mediapipe pyserial
```

**2. Flash the ESP32**

Open `firmware/esp32_hand.ino` in the Arduino IDE and install the `ESP32Servo` library. Pick your board and port, then upload.

**3. Set your serial port**

In `software/hand_tracking.py`, change `COM8` to whichever port your ESP32 is on:

```python
esp = serial.Serial("COM8", 115200, timeout=0.1)
```

**4. Start it up**

```bash
python software/hand_tracking.py
```

Hold your hand up to the webcam and move your fingers. Press <kbd>Q</kbd> to quit.

> [!TIP]
> If the port won't open, close the Arduino Serial Monitor. Only one program can use the port at a time.


## What's next

- [ ] Better finger calibration
- [ ] Tougher parts and tighter joints
- [ ] Force feedback, so it knows how hard it's gripping
- [ ] Touch sensing in the fingertips
- [ ] Running without a computer

## Contributing

Fork it, print it, change it. If you improve the linkage or the tracking, or you just have an idea, open an issue or a pull request.
