# Suspicious Object Detection System 🔍

A real-time AI-powered system that detects dangerous objects (knives, weapons, etc.) from camera streams using YOLOv8.

## 📋 Table of Contents
- [Architecture](#architecture)
- [How It Works](#how-it-works)
- [Installation](#installation)
- [Usage](#usage)
- [Code Explanation](#code-explanation)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    VIDEO SOURCE                         │
│              (Webcam / IP Camera / Video File)          │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│                 FRAME CAPTURE (OpenCV)                  │
│  - Reads video stream frame by frame                    │
│  - Handles different video formats                      │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              YOLO OBJECT DETECTION                      │
│  - Pre-trained YOLOv8 model                            │
│  - Detects 80+ object classes                          │
│  - Returns: bounding boxes, class labels, confidence   │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              SUSPICIOUS OBJECT FILTER                   │
│  - Checks if detected object is in suspicious list     │
│  - Objects: knife, scissors, bat, etc.                 │
│  - Applies confidence threshold                        │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│                  ALERT SYSTEM                           │
│  - Triggers alerts for suspicious objects              │
│  - Cooldown timer prevents spam                        │
│  - Logs detections with timestamps                     │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              VISUALIZATION & DISPLAY                    │
│  - Draws bounding boxes (RED = suspicious)             │
│  - Shows labels and confidence scores                  │
│  - Displays FPS and statistics                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🔬 How It Works

### 1. **Video Capture**
```python
cap = cv2.VideoCapture(0)  # 0 = default webcam
ret, frame = cap.read()     # Read one frame
```
- OpenCV captures frames from your camera
- Each frame is a 3D array (height × width × colors)
- Runs in a continuous loop

### 2. **YOLO Detection**
```python
results = self.model(frame, conf=0.5)
```
**What is YOLO?**
- YOLO = "You Only Look Once"
- Deep learning model trained on millions of images
- Can detect 80 different object types
- Very fast: 30-60 FPS on good hardware

**How YOLO Works:**
1. Divides image into grid cells
2. Each cell predicts objects in it
3. Returns bounding boxes + class labels + confidence scores

### 3. **Filtering Suspicious Objects**
```python
suspicious_objects = {
    'knife': 'Knife Detected',
    'scissors': 'Scissors Detected',
    'bottle': 'Glass Bottle Detected',
    'baseball bat': 'Baseball Bat Detected'
}
```
- We define which objects are "suspicious"
- Check each detection against this list
- Only flag matching objects

### 4. **Alert System**
```python
if is_suspicious:
    send_alert(object_name)
```
- Cooldown timer prevents spam (3 seconds)
- Prints timestamp + alert message
- Can be extended to send emails/SMS

### 5. **Visualization**
```python
cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
cv2.putText(frame, label, position, font, size, color)
```
- Red boxes for suspicious objects
- Green boxes for normal objects
- Labels show object name + confidence

---

## 💻 Installation

### Prerequisites
- Python 3.8 or higher
- Webcam (or video file)
- 4GB+ RAM recommended

### Step 1: Install Dependencies
```bash
chmod +x install.sh
./install.sh
```

Or manually:
```bash
pip install --break-system-packages opencv-python ultralytics numpy pillow
```

### Step 2: Run the Detector
```bash
python suspicious_object_detector.py
```

---

## 🚀 Usage

### Basic Usage (Webcam)
```bash
python suspicious_object_detector.py
```

### Use Video File Instead
Edit the code, change this line:
```python
detector.run(video_source='path/to/your/video.mp4')
```

### Use IP Camera
```python
detector.run(video_source='rtsp://username:password@ip:port/stream')
```

### Controls
- **Press 'q'**: Quit the application
- **Ctrl+C**: Emergency stop

---

## 📖 Code Explanation

### Class Structure

#### `SuspiciousObjectDetector`
The main class that handles everything.

**Key Methods:**

1. **`__init__()`** - Constructor
   - Loads the YOLO model
   - Sets up configuration
   - Defines suspicious objects list

2. **`detect_objects(frame)`** - Object Detection
   - Takes an image frame
   - Runs YOLO inference
   - Returns detection results

3. **`is_suspicious(class_name)`** - Filtering
   - Checks if object is in suspicious list
   - Returns True/False

4. **`send_alert(object_name)`** - Alert System
   - Checks cooldown timer
   - Prints alert with timestamp
   - Updates statistics

5. **`draw_detections(frame, results)`** - Visualization
   - Draws bounding boxes
   - Adds labels
   - Color codes by threat level

6. **`run(video_source)`** - Main Loop
   - Captures video frames
   - Processes each frame
   - Displays results
   - Handles keyboard input

### Key Variables

```python
confidence_threshold = 0.5  # Minimum 50% confidence to detect
alert_cooldown = 3          # 3 seconds between alerts
frame_count = 0             # Total frames processed
detection_count = 0         # Total alerts triggered
```

### Data Flow Example

```
Frame captured
    ↓
[640x480x3 numpy array]
    ↓
YOLO processes it
    ↓
Results: [
    {box: [100,150,200,300], class: 'knife', conf: 0.87},
    {box: [400,200,500,350], class: 'person', conf: 0.92}
]
    ↓
Filter: 'knife' is suspicious!
    ↓
Alert: "⚠️ ALERT [14:23:15]: Knife Detected"
    ↓
Draw red box around knife
    ↓
Display frame with annotations
```

---

## 🎨 Customization

### 1. Add More Suspicious Objects

YOLO can detect these 80 classes:
```
person, bicycle, car, motorcycle, airplane, bus, train, truck, boat,
traffic light, fire hydrant, stop sign, parking meter, bench, bird, cat,
dog, horse, sheep, cow, elephant, bear, zebra, giraffe, backpack, umbrella,
handbag, tie, suitcase, frisbee, skis, snowboard, sports ball, kite,
baseball bat, baseball glove, skateboard, surfboard, tennis racket, bottle,
wine glass, cup, fork, knife, spoon, bowl, banana, apple, sandwich, orange,
broccoli, carrot, hot dog, pizza, donut, cake, chair, couch, potted plant,
bed, dining table, toilet, tv, laptop, mouse, remote, keyboard, cell phone,
microwave, oven, toaster, sink, refrigerator, book, clock, vase, scissors,
teddy bear, hair drier, toothbrush
```

Add to `suspicious_objects` dictionary:
```python
self.suspicious_objects = {
    'knife': 'Knife Detected',
    'scissors': 'Scissors Detected',
    'baseball bat': 'Weapon Detected',
    'bottle': 'Potential Weapon',
    # Add your own:
    'cell phone': 'Unauthorized Phone Use',
    'backpack': 'Unattended Bag'
}
```

### 2. Adjust Sensitivity
```python
# More sensitive (more detections, more false positives)
confidence_threshold = 0.3

# Less sensitive (fewer detections, more accurate)
confidence_threshold = 0.7
```

### 3. Change Alert Cooldown
```python
self.alert_cooldown = 5  # 5 seconds between alerts
```

### 4. Use Different YOLO Model

```python
# Faster but less accurate
detector = SuspiciousObjectDetector(model_name='yolov8n.pt')

# Slower but more accurate
detector = SuspiciousObjectDetector(model_name='yolov8m.pt')
detector = SuspiciousObjectDetector(model_name='yolov8l.pt')
detector = SuspiciousObjectDetector(model_name='yolov8x.pt')
```

### 5. Add Email Alerts

In `send_alert()` method, add:
```python
import smtplib
from email.mime.text import MIMEText

def send_email_alert(self, object_name):
    msg = MIMEText(f"Suspicious object detected: {object_name}")
    msg['Subject'] = 'Security Alert!'
    msg['From'] = 'your_email@gmail.com'
    msg['To'] = 'recipient@gmail.com'
    
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login('your_email@gmail.com', 'your_password')
        server.send_message(msg)
```

### 6. Save Detection Screenshots

```python
def save_screenshot(self, frame, object_name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"alert_{object_name}_{timestamp}.jpg"
    cv2.imwrite(filename, frame)
```

---

## 🐛 Troubleshooting

### "Could not open video source"
- **Check webcam connection**
- Try different source number: `video_source=1` or `2`
- Test webcam with: `python -c "import cv2; print(cv2.VideoCapture(0).read())"`

### "Model not found"
- First run downloads model automatically (may take time)
- Check internet connection
- Model downloads to: `~/.cache/torch/hub/ultralytics/`

### Low FPS / Slow Performance
- Use smaller model: `yolov8n.pt` (nano - fastest)
- Reduce frame size: `frame = cv2.resize(frame, (640, 480))`
- Use GPU if available (requires CUDA)

### Too Many False Alerts
- Increase confidence: `confidence_threshold = 0.7`
- Increase cooldown: `alert_cooldown = 5`

### No Objects Detected
- Lower confidence: `confidence_threshold = 0.3`
- Check lighting conditions
- Ensure objects are clearly visible

---

## 📚 Learning Resources

### Understanding YOLO
- [YOLO Official Documentation](https://docs.ultralytics.com/)
- [How YOLO Works (Video)](https://www.youtube.com/watch?v=ag3DLKsl2vk)

### OpenCV Tutorials
- [OpenCV Python Tutorial](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)

### Next Steps for Learning
1. ✅ **You are here**: Object detection basics
2. 📍 Add object tracking (track same object across frames)
3. 📍 Add behavior analysis (detect running, loitering)
4. 📍 Train custom model for specific objects
5. 📍 Deploy on edge device (Raspberry Pi, Jetson Nano)

---

## 🎯 Project Roadmap

### Phase 1 (Current): Object Detection ✅
- [x] Real-time camera input
- [x] YOLO object detection
- [x] Suspicious object filtering
- [x] Alert system

### Phase 2: Tracking & Behavior
- [ ] Track objects across frames
- [ ] Detect loitering (person staying too long)
- [ ] Detect running/unusual movement
- [ ] Count people in area

### Phase 3: Advanced Features
- [ ] Multi-camera support
- [ ] Database logging
- [ ] Web dashboard
- [ ] Mobile app notifications

### Phase 4: Custom Training
- [ ] Collect custom dataset
- [ ] Train on specific objects (your knife types, uniforms, etc.)
- [ ] Fine-tune for your environment

---

## 🤝 Contributing

Want to improve this? Here are ideas:
- Add sound alerts
- Web interface for viewing
- Database storage for events
- Heat map of detections
- Integration with home automation

---

## 📄 License

Free to use for learning purposes.

---

## 💡 Tips for Beginners

1. **Start Simple**: Run the basic version first, understand it, then customize
2. **Experiment**: Change the suspicious objects list, try different videos
3. **Read Error Messages**: They usually tell you exactly what's wrong
4. **Test in Good Lighting**: Computer vision works best with clear, bright images
5. **Be Patient**: First run downloads the model (~6MB), takes a minute

---

## 📞 Need Help?

Common questions answered in Troubleshooting section above!

Happy learning! 🚀
# Real-time-Suspicious-Activity-Detection
