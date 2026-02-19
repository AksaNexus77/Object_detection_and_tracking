# QUICK REFERENCE GUIDE
## Student: Akbar Ali

---

## 🚀 INSTALLATION (One Command)

```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install opencv-python ultralytics numpy pandas tabulate
```

---

## ⚡ QUICK START

```bash
# Run main program
python object_detection_tracking.py

# Generate analysis tables
python performance_analysis.py
```

---

## 🎮 KEYBOARD CONTROLS

| Key | Action |
|-----|--------|
| **q** | Quit program |
| **s** | Save screenshot |
| **Ctrl+C** | Stop execution |

---

## 📋 ASSIGNMENT PARTS

### Part A - Object Detection
```bash
python object_detection_tracking.py
# Choose option 1 or 2
```

### Part B - Object Tracking
```bash
python object_detection_tracking.py
# Choose option 3
```

### Part C - Performance Analysis
```bash
python performance_analysis.py
```

---

## 🎯 TEST SCENARIOS

### Confidence Threshold Test
- **0.25**: Many detections (high recall, low precision)
- **0.50**: Balanced (recommended)
- **0.75**: Few detections (low recall, high precision)

### Tracking Tests
1. **Single object** - Hold one object, move slowly
2. **Multiple objects** - Show 2-3 objects, move separately
3. **Occlusion** - Hide object, then show again
4. **Fast movement** - Move object quickly
5. **Low light** - Reduce lighting, observe performance

---

## 📊 WHAT TO MEASURE

### For Each Test:
- Average FPS
- Min/Max FPS
- Average inference time
- Number of detections
- ID stability (for tracking)
- Number of ID switches

---

## 📸 SCREENSHOTS NEEDED

1. Detection with confidence 0.25
2. Detection with confidence 0.50
3. Detection with confidence 0.75
4. Tracking with single object
5. Tracking with multiple objects
6. Tracking during occlusion

**Tip**: Press 's' to save screenshot

---

## 📈 TABLES TO CREATE

1. **FPS Measurement Table**
   - Detection only
   - Detection + Tracking
   - Inference time

2. **Confidence Comparison Table**
   - Thresholds: 0.25, 0.50, 0.75
   - FPS, detections, false positives

3. **Performance Analysis Table**
   - Single object
   - Multiple objects
   - Fast movement
   - Low light
   - Occlusion

---

## 🧠 CONCEPTUAL QUESTIONS (Short Answers)

### 1. Why is detection heavier than tracking?
Detection analyzes entire frame, tracking predicts based on previous frames.

### 2. Role of Kalman Filter?
Predicts object motion, reduces noise, handles occlusions.

### 3. Why ID switching occurs?
Occlusion, similar appearances, fast motion, detection failures.

### 4. Why NMS required?
Removes duplicate bounding boxes for same object.

### 5. Why YOLO for real-time?
Single-pass detection, fast architecture, designed for speed.

---

## 🔧 COMMON CODE SNIPPETS

### Change Webcam
```python
cap = cv2.VideoCapture(1)  # Try 0, 1, 2...
```

### Change Model
```python
detector = ObjectDetectionTracking(model_name='yolov8s.pt')
```

### Change Confidence
```python
detector = ObjectDetectionTracking(confidence_threshold=0.7)
```

### Reduce Resolution
```python
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

---

## 🐛 TROUBLESHOOTING

| Problem | Solution |
|---------|----------|
| Webcam not opening | Try `cap = cv2.VideoCapture(1)` |
| Low FPS | Use yolov8n.pt, reduce resolution |
| Too many detections | Increase confidence to 0.7 |
| Missing objects | Decrease confidence to 0.3 |
| Import errors | Run `pip install -r requirements.txt` |

---

## 📦 FILE STRUCTURE

```
project/
├── object_detection_tracking.py    # Main code
├── performance_analysis.py         # Analysis
├── CONCEPTUAL_ANSWERS.md          # Theory
├── README.md                       # Full guide
├── QUICK_REFERENCE.md             # This file
└── requirements.txt               # Dependencies
```

---

## ✅ SUBMISSION CHECKLIST

**Code:**
- [ ] object_detection_tracking.py
- [ ] performance_analysis.py

**Documentation:**
- [ ] CONCEPTUAL_ANSWERS.md
- [ ] README.md

**Screenshots (6 total):**
- [ ] Detection conf 0.25
- [ ] Detection conf 0.50
- [ ] Detection conf 0.75
- [ ] Tracking single
- [ ] Tracking multiple
- [ ] Tracking occlusion

**Tables (3 CSV files):**
- [ ] FPS measurements
- [ ] Confidence comparison
- [ ] Performance analysis

**Theory:**
- [ ] All 5 questions answered

---

## 💡 PRO TIPS

1. **Test in good lighting** for best results
2. **Use common objects** (phone, laptop, person)
3. **Keep camera steady** for better FPS
4. **Run multiple times** for accurate averages
5. **Note observations** during each test
6. **Take clear screenshots** with all info visible

---

## 🎯 EXPECTED RESULTS

| Metric | Value |
|--------|-------|
| FPS (Detection) | 25-35 |
| FPS (Tracking) | 20-30 |
| Inference Time | 30-50ms |
| ID Stability | Good (simple scenes) |
| ID Switches | 0-3 (complex scenes) |

---

## 📞 YOLO CLASS NAMES

Common objects YOLO can detect:
- person, car, bus, truck, bicycle, motorcycle
- dog, cat, bird, horse, cow, sheep
- cell phone, laptop, keyboard, mouse
- cup, bottle, wine glass, fork, knife
- chair, couch, bed, dining table
- (80 classes total)

---

**Student: Ilyas Khan**
**Quick Reference Guide**
**Real-Time Object Detection & Tracking**
