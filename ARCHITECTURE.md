# Detailed Architecture Explanation

## System Components Breakdown

### 1. VIDEO INPUT LAYER
```
┌─────────────────────────────────────────┐
│         Video Source Options            │
├─────────────────────────────────────────┤
│  • Webcam (USB/Built-in)                │
│  • IP Camera (RTSP stream)              │
│  • Video File (.mp4, .avi, etc.)        │
│  • Screen capture                       │
└─────────────────────────────────────────┘
         │
         │ Provides video frames at 30 FPS
         ▼
```

**What happens:**
- OpenCV connects to video source
- Continuously grabs frames (images)
- Each frame = 640x480 pixels x 3 colors (RGB)
- Frame = numpy array of shape (480, 640, 3)

**Code:**
```python
cap = cv2.VideoCapture(0)  # Open camera
ret, frame = cap.read()     # Get one frame
# frame is now a 3D array of pixel values
```

---

### 2. FRAME PROCESSING LAYER
```
┌─────────────────────────────────────────┐
│         Frame Pre-processing            │
├─────────────────────────────────────────┤
│  • Resize if needed                     │
│  • Convert color space                  │
│  • Normalize pixel values               │
└─────────────────────────────────────────┘
         │
         │ Prepared frame
         ▼
```

**What happens:**
- Frame might be resized for faster processing
- YOLO expects specific input format
- Pixel values normalized (0-255 → 0-1)

---

### 3. AI DETECTION LAYER (YOLO)
```
┌─────────────────────────────────────────┐
│         YOLOv8 Neural Network           │
├─────────────────────────────────────────┤
│  Input: Image (640x640 pixels)          │
│                                         │
│  Processing:                            │
│  ┌─────────────────────────────────┐   │
│  │ Convolutional Layers (Feature   │   │
│  │ extraction from image)          │   │
│  └─────────────────────────────────┘   │
│           ▼                             │
│  ┌─────────────────────────────────┐   │
│  │ Detection Heads (Find objects   │   │
│  │ at different scales)            │   │
│  └─────────────────────────────────┘   │
│           ▼                             │
│  Output: Detections                     │
│  [                                      │
│    {                                    │
│      bbox: [x1, y1, x2, y2],           │
│      class: 'knife',                    │
│      confidence: 0.87                   │
│    },                                   │
│    {                                    │
│      bbox: [x3, y3, x4, y4],           │
│      class: 'person',                   │
│      confidence: 0.92                   │
│    }                                    │
│  ]                                      │
└─────────────────────────────────────────┘
         │
         │ Detection results
         ▼
```

**What happens inside YOLO:**

1. **Feature Extraction (Convolutional Layers)**
   - Learns to recognize edges, textures, shapes
   - Like: "This area has a sharp edge" → might be knife
   - Multiple layers learn increasingly complex features

2. **Object Detection**
   - Divides image into grid (e.g., 20x20 = 400 cells)
   - Each cell asks: "Is there an object here?"
   - Predicts: bounding box + class + confidence

3. **Non-Max Suppression**
   - Removes duplicate detections
   - Keeps only best detection per object

**Example:**
```
Input frame:
  [Person holding knife in kitchen]

YOLO processes:
  Cell (10,5): "90% sure there's a person here"
  Cell (12,7): "87% sure there's a knife here"
  Cell (15,3): "95% sure there's a bottle here"

Output:
  Detection 1: person, confidence=0.90, box=[100,50,300,400]
  Detection 2: knife, confidence=0.87, box=[250,150,280,200]
  Detection 3: bottle, confidence=0.95, box=[350,100,380,250]
```

---

### 4. FILTERING & LOGIC LAYER
```
┌─────────────────────────────────────────┐
│      Suspicious Object Filter           │
├─────────────────────────────────────────┤
│  For each detection:                    │
│                                         │
│  1. Check confidence >= threshold       │
│     (e.g., >= 50%)                      │
│                                         │
│  2. Check if class in suspicious list   │
│     suspicious_objects = {              │
│       'knife': True,                    │
│       'scissors': True,                 │
│       'person': False                   │
│     }                                   │
│                                         │
│  3. If both True → ALERT!               │
└─────────────────────────────────────────┘
         │
         │ Filtered detections
         ▼
```

**Logic Flow:**
```python
for detection in all_detections:
    confidence = detection.confidence
    class_name = detection.class_name
    
    # Step 1: Confidence check
    if confidence < 0.5:
        continue  # Skip low confidence
    
    # Step 2: Suspicious check
    if class_name in suspicious_objects:
        # Step 3: ALERT!
        trigger_alert(class_name)
        mark_as_suspicious = True
    else:
        mark_as_suspicious = False
```

**Example:**
```
Detections received:
  1. person (conf=0.92) → Not suspicious
  2. knife (conf=0.87)  → SUSPICIOUS! ⚠️
  3. bottle (conf=0.95) → SUSPICIOUS! ⚠️
  4. chair (conf=0.45)  → Ignored (low confidence)

Result: 2 alerts triggered
```

---

### 5. ALERT SYSTEM
```
┌─────────────────────────────────────────┐
│           Alert Manager                 │
├─────────────────────────────────────────┤
│  Cooldown System:                       │
│                                         │
│  last_alert_time = {                    │
│    'knife': 14:30:15,                   │
│    'bottle': 14:30:18                   │
│  }                                      │
│                                         │
│  New detection: knife at 14:30:17       │
│  Check: 17 - 15 = 2 seconds             │
│  Cooldown = 3 seconds                   │
│  2 < 3 → Skip alert (too soon)          │
│                                         │
│  New detection: knife at 14:30:20       │
│  Check: 20 - 15 = 5 seconds             │
│  5 > 3 → SEND ALERT! ✅                 │
└─────────────────────────────────────────┘
         │
         │ Alert triggered
         ▼
┌─────────────────────────────────────────┐
│         Alert Actions                   │
├─────────────────────────────────────────┤
│  1. Console: Print message              │
│     "⚠️ [14:30:20] Knife Detected"      │
│                                         │
│  2. Visual: Draw red box                │
│                                         │
│  3. Optional (future):                  │
│     • Send email                        │
│     • Send SMS                          │
│     • Save screenshot                   │
│     • Sound alarm                       │
│     • Log to database                   │
└─────────────────────────────────────────┘
```

**Why cooldown?**
```
Without cooldown:
14:30:15.0 - Knife detected!
14:30:15.1 - Knife detected!
14:30:15.2 - Knife detected!
14:30:15.3 - Knife detected!
... (spam!)

With 3-second cooldown:
14:30:15.0 - Knife detected!
14:30:15.1 - [skipped]
14:30:16.5 - [skipped]
14:30:18.5 - Knife detected!
... (manageable)
```

---

### 6. VISUALIZATION LAYER
```
┌─────────────────────────────────────────┐
│        Draw on Frame                    │
├─────────────────────────────────────────┤
│  For each detection:                    │
│                                         │
│  1. Get bounding box coordinates        │
│     (x1, y1) = top-left corner          │
│     (x2, y2) = bottom-right corner      │
│                                         │
│  2. Choose color                        │
│     if suspicious:                      │
│       color = RED (0, 0, 255)           │
│     else:                               │
│       color = GREEN (0, 255, 0)         │
│                                         │
│  3. Draw rectangle                      │
│     cv2.rectangle(frame, (x1,y1),       │
│                   (x2,y2), color, 3)    │
│                                         │
│  4. Add label                           │
│     text = "⚠️ knife: 0.87"             │
│     cv2.putText(frame, text, ...)       │
│                                         │
│  5. Add info panel                      │
│     • Frame count                       │
│     • Alert count                       │
│     • FPS                               │
└─────────────────────────────────────────┘
         │
         │ Annotated frame
         ▼
┌─────────────────────────────────────────┐
│         Display Window                  │
├─────────────────────────────────────────┤
│  cv2.imshow('Detection', frame)         │
│                                         │
│  Shows:                                 │
│  ┌─────────────────────────────────┐   │
│  │ [INFO PANEL]                    │   │
│  │ Frame: 1247  Alerts: 3          │   │
│  │                                 │   │
│  │  ┌─────────────────┐            │   │
│  │  │   [Person]      │            │   │
│  │  │                 │            │   │
│  │  │  ⚠️┌──────┐     │            │   │
│  │  │    │KNIFE │     │            │   │
│  │  │    └──────┘     │            │   │
│  │  └─────────────────┘            │   │
│  │                                 │   │
│  │  FPS: 28                        │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

---

## Data Structures

### Detection Object
```python
{
    'bbox': [x1, y1, x2, y2],     # Bounding box coordinates
    'class_id': 43,                # Integer ID (43 = knife)
    'class_name': 'knife',         # Human-readable name
    'confidence': 0.87,            # Confidence score (0-1)
    'timestamp': '14:30:15'        # When detected
}
```

### Frame Data
```python
frame = numpy.array([
    [[255, 0, 0], [0, 255, 0], ...],  # Row 1 (pixels)
    [[128, 64, 32], [200, 100, 50], ...],  # Row 2
    ...
])
# Shape: (height=480, width=640, channels=3)
# Type: uint8 (0-255)
```

---

## Performance Metrics

### Processing Pipeline Timing
```
Single Frame Processing (~33ms total for 30 FPS):

1. Capture frame:          ~1ms
2. YOLO inference:         ~25ms  (GPU) or ~100ms (CPU)
3. Filter detections:      ~0.1ms
4. Draw boxes:             ~2ms
5. Display:                ~5ms
                          -------
Total:                     ~33ms (GPU) or ~108ms (CPU)

FPS = 1000ms / 33ms ≈ 30 FPS (GPU)
FPS = 1000ms / 108ms ≈ 9 FPS (CPU)
```

### Memory Usage
```
YOLO Model:     ~6 MB (yolov8n)
Frame buffer:   ~1 MB per frame
Total RAM:      ~100-200 MB
```

---

## Error Handling Flow

```
┌─────────────────────────────────────────┐
│         Main Loop (try/except)          │
├─────────────────────────────────────────┤
│                                         │
│  try:                                   │
│    while True:                          │
│      frame = capture_frame()            │
│        ↓                                │
│      [Camera disconnected?]             │
│        ├─ Yes → ret=False               │
│        │        print error             │
│        │        break loop              │
│        └─ No → continue                 │
│                                         │
│      results = detect(frame)            │
│        ↓                                │
│      [YOLO error?]                      │
│        ├─ Yes → catch exception         │
│        │        log error               │
│        │        skip frame              │
│        └─ No → continue                 │
│                                         │
│      display(results)                   │
│        ↓                                │
│      [User pressed 'q'?]                │
│        ├─ Yes → break loop              │
│        └─ No → continue                 │
│                                         │
│  except KeyboardInterrupt:              │
│    print("Stopped by user")             │
│    cleanup()                            │
│                                         │
│  finally:                               │
│    release_camera()                     │
│    close_windows()                      │
│    print_statistics()                   │
└─────────────────────────────────────────┘
```

---

## Extending the System

### Adding New Features - Where to Modify

**1. Add new suspicious objects:**
```python
# In __init__ method
self.suspicious_objects = {
    'knife': 'Knife Detected',
    'gun': 'FIREARM DETECTED',      # ← Add here
    'syringe': 'Syringe Detected'   # ← Add here
}
```

**2. Add email alerts:**
```python
# In send_alert method
def send_alert(self, object_name):
    # Existing code...
    
    # Add this:
    if self.email_enabled:
        self.send_email(object_name)  # ← New function
```

**3. Add object tracking:**
```python
# After detection
from sort import Sort  # Object tracker

tracker = Sort()
tracked = tracker.update(detections)
# Now you can track same object across frames
```

**4. Add database logging:**
```python
# In send_alert method
import sqlite3

def log_to_database(self, detection):
    conn = sqlite3.connect('alerts.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO alerts (timestamp, object, confidence)
        VALUES (?, ?, ?)
    ''', (datetime.now(), detection.class_name, detection.confidence))
    conn.commit()
```

---

## Complete Flow Example

Let's trace one frame through the entire system:

```
TIME: 14:30:15.000

1. CAPTURE
   Camera provides: 640x480x3 RGB image
   
2. YOLO DETECTION (25ms)
   Input: [640x480x3 array]
   Output: [
     {bbox:[100,150,200,300], class:'person', conf:0.92},
     {bbox:[250,180,285,220], class:'knife', conf:0.87},
     {bbox:[400,50,450,200], class:'bottle', conf:0.65}
   ]
   
3. FILTERING
   person: conf=0.92 ✓, suspicious=False → Green box
   knife:  conf=0.87 ✓, suspicious=True  → Red box + ALERT
   bottle: conf=0.65 ✓, suspicious=True  → Red box + ALERT
   
4. ALERT CHECK
   knife: Last alert at 14:30:12 (3s ago) → OK to alert
   bottle: Last alert at 14:30:14 (1s ago) → Too soon, skip
   
   Output: "⚠️ [14:30:15] Knife Detected"
   
5. VISUALIZATION
   Draw green box around person
   Draw red box around knife with "⚠️ knife: 0.87"
   Draw red box around bottle with "⚠️ bottle: 0.65"
   Add info panel: Frame 1247, Alerts: 3, FPS: 28
   
6. DISPLAY
   Show annotated frame in window
   
TOTAL TIME: 33ms
NEXT FRAME: 14:30:15.033
```

This is your complete system working together!
