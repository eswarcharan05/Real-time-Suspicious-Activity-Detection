# Quick Start Guide 🚀

Get up and running in 5 minutes!

## Step 1: Install Dependencies (2 minutes)

```bash
chmod +x install.sh
./install.sh
```

This installs:
- OpenCV (camera handling)
- Ultralytics (YOLO AI model)
- NumPy (array processing)
- Pillow (image handling)

---

## Step 2: Test Your Setup (1 minute)

```bash
python test_setup.py
```

This checks:
- ✅ All packages installed correctly
- ✅ Camera is accessible
- ✅ YOLO model downloads and loads

**First run downloads YOLO model (~6MB) - takes ~1 minute**

---

## Step 3: Run the Detector! (30 seconds)

```bash
python suspicious_object_detector.py
```

You should see:
```
🚀 Initializing Suspicious Object Detector...
📦 Loading YOLO model: yolov8n.pt
✅ Detector initialized successfully!
🎯 Monitoring for: ['knife', 'scissors', 'bottle', 'baseball bat']
📹 Starting video capture from source: 0
✅ Video capture started successfully!
```

---

## Step 4: Test It!

1. **Look at the camera** - you should see a window with video
2. **Hold up a knife or scissors** - it should draw a RED box and print:
   ```
   ⚠️ ALERT [14:30:15]: Knife Detected
   ```
3. **Press 'q'** to quit

---

## Common First-Run Issues

### "Could not open camera"
**Fix:** Try a different camera number
```python
# Edit suspicious_object_detector.py, line at bottom:
detector.run(video_source=1)  # Try 1, 2, 3, etc.
```

### "No module named 'cv2'"
**Fix:** Run install script again
```bash
./install.sh
```

### Camera opens but nothing detected
**Fix:** Lower confidence threshold
```python
# Edit suspicious_object_detector.py, line ~40:
confidence_threshold=0.3  # Was 0.5
```

### Too many false alerts
**Fix:** Increase confidence threshold
```python
confidence_threshold=0.7  # Was 0.5
```

---

## What You'll See

```
┌─────────────────────────────────────────────┐
│ Suspicious Object Detector                  │
│ Frame: 1247  Alerts: 3                      │
│ Press 'q' to quit                           │
│                                             │
│  ┌─────────────────┐                        │
│  │   [Person]      │  ← Green box (normal)  │
│  │                 │                        │
│  │  ⚠️┌──────┐     │  ← Red box (danger!)  │
│  │    │KNIFE │     │                        │
│  │    │0.87  │     │                        │
│  │    └──────┘     │                        │
│  └─────────────────┘                        │
│                                             │
│                            FPS: 28          │
└─────────────────────────────────────────────┘
```

Console output:
```
⚠️ ALERT [14:30:15]: Knife Detected
⚠️ ALERT [14:30:22]: Scissors Detected
⚠️ ALERT [14:30:35]: Knife Detected
```

When you quit (press 'q'):
```
👋 Quitting...

==================================================
📊 Session Statistics
==================================================
Total Frames Processed: 1247
Total Alerts Triggered: 3
==================================================
```

---

## Next Steps

### 1. **Customize suspicious objects**
Edit the list of objects to detect:
```python
# In suspicious_object_detector.py, line ~45:
self.suspicious_objects = {
    'knife': 'Knife Detected',
    'scissors': 'Scissors Detected',
    'backpack': 'Unattended Bag',  # ← Add your own
    'cell phone': 'Phone Use'      # ← Add your own
}
```

### 2. **Adjust sensitivity**
```python
# Line ~40:
confidence_threshold=0.7  # Higher = less sensitive
```

### 3. **Test with video file**
```python
# Line at bottom:
detector.run(video_source='path/to/video.mp4')
```

### 4. **Read the full documentation**
- `README.md` - Complete guide
- `ARCHITECTURE.md` - How it works
- `config.ini` - Easy configuration

---

## Files You Have

```
📁 Your Project
├── suspicious_object_detector.py  ← Main program
├── requirements.txt               ← Dependencies list
├── install.sh                     ← Installation script
├── test_setup.py                  ← Test script
├── config.ini                     ← Configuration
├── README.md                      ← Full documentation
├── ARCHITECTURE.md                ← System design
└── QUICKSTART.md                  ← This file
```

---

## Learning Path

✅ **You are here**: Basic object detection
⬜ **Next**: Add object tracking
⬜ **Then**: Detect behaviors (loitering, running)
⬜ **Finally**: Train custom models

---

## Need Help?

1. Read `README.md` - Troubleshooting section
2. Check `ARCHITECTURE.md` - Understand how it works
3. Run `test_setup.py` - Diagnose issues

---

## Pro Tips

1. **Good lighting** = better detection
2. **Clear objects** = higher confidence
3. **Start simple** = add features gradually
4. **Experiment** = learn by trying different settings

---

Happy detecting! 🎯

For questions, check README.md or ARCHITECTURE.md
