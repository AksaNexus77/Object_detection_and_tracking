# Real-Time Object Detection & Tracking Assignment
## Student: Akbar Ali

This project implements real-time object detection and tracking using YOLOv8 and webcam feed.

---

## 📋 TABLE OF CONTENTS
1. [Installation](#installation)
2. [Quick Start](#quick-start)
3. [Part A - Object Detection](#part-a---object-detection)
4. [Part B - Object Tracking](#part-b---object-tracking)
5. [Part C - Performance Analysis](#part-c---performance-analysis)
6. [Understanding the Code](#understanding-the-code)
7. [Troubleshooting](#troubleshooting)

---

## 🔧 INSTALLATION

### Step 1: Install Python Libraries

Open terminal/command prompt and run these commands:

```bash
# Install OpenCV for video processing
pip install opencv-python

# Install Ultralytics YOLOv8
pip install ultralytics

# Install NumPy for numerical operations
pip install numpy

# Install Pandas for data analysis
pip install pandas

# Install Tabulate for table formatting
pip install tabulate
```

**One-line installation:**
```bash
pip install opencv-python ultralytics numpy pandas tabulate
```

### Step 2: Verify Installation

```bash
python -c "import cv2; import ultralytics; print('Installation successful!')"
```

### Step 3: Download Files

Make sure you have these files in the same folder:
- `object_detection_tracking.py` (main code)
- `performance_analysis.py` (analysis script)
- `CONCEPTUAL_ANSWERS.md` (theory questions)

---

## 🚀 QUICK START

### Run the Main Program

```bash
python object_detection_tracking.py
```

You'll see a menu:
```
1. Part A - Real-time Detection (default confidence)
2. Part A - Confidence Threshold Experiment
3. Part B - Object Tracking
4. Run All Tests
5. Exit
```

**Controls During Execution:**
- Press **'q'** to quit
- Press **'s'** to save screenshot
- Press **Ctrl+C** to stop

---

## 📹 PART A - OBJECT DETECTION

### What This Does:
Detects objects in real-time from your webcam and draws bounding boxes around them.

### How to Run:

**Method 1: Using Menu**
```bash
python object_detection_tracking.py
# Choose option 1
```

**Method 2: Direct Python Code**
```python
from object_detection_tracking import part_a_detection

# Run with default confidence (0.5)
part_a_detection()

# Or specify confidence threshold
part_a_detection(confidence_threshold=0.25)
```

### What You'll See:
- Green bounding boxes around detected objects
- Class name (e.g., "person", "cell phone", "laptop")
- Confidence score (e.g., 0.87 = 87% confident)
- FPS (frames per second)
- Inference time (how long detection takes)

### Screenshot:
Press 's' to save. File saved as: `detection_conf0.5_<timestamp>.jpg`

---

## 🎯 CONFIDENCE THRESHOLD EXPERIMENT

### What This Does:
Tests detection with three different confidence levels to compare results.

### How to Run:

**Using Menu:**
```bash
python object_detection_tracking.py
# Choose option 2
```

### What Happens:
The program runs detection 3 times with different thresholds:
1. **Confidence 0.25**: Detects many objects (including uncertain ones)
2. **Confidence 0.50**: Balanced detection (default)
3. **Confidence 0.75**: Only very confident detections

### Understanding Results:

**Low Confidence (0.25):**
- ✅ Catches almost everything
- ❌ Many false positives (wrong detections)
- 📊 Lower FPS (more objects to process)

**Medium Confidence (0.50):**
- ✅ Good balance
- ✅ Few false positives
- 📊 Best FPS

**High Confidence (0.75):**
- ✅ Very accurate detections
- ❌ Misses some real objects
- 📊 Highest FPS (fewer objects)

---

## 🏃 PART B - OBJECT TRACKING

### What This Does:
Tracks objects across frames and assigns unique IDs to each object.

### How to Run:

**Using Menu:**
```bash
python object_detection_tracking.py
# Choose option 3
```

### What You'll See:
- **Unique IDs**: Each object gets a number (ID:1, ID:2, etc.)
- **Colored Boxes**: Each ID has a different color
- **Trajectory**: White line showing object's path
- **Persistent IDs**: Same object keeps same ID across frames

### Test Cases to Try:

**1. Single Object Movement:**
- Hold an object (phone, cup, etc.)
- Move it around slowly
- ✅ ID should remain constant

**2. Multiple Objects:**
- Show 2-3 objects simultaneously
- Move them in different directions
- ✅ Each should have different ID

**3. Occlusion Test:**
- Show an object (ID:1)
- Hide it behind your hand
- Show it again
- ❓ Does it keep ID:1 or get a new ID?

**4. Fast Movement:**
- Move object quickly
- ❓ Does tracking keep up?
- ❓ Does ID change?

### Screenshot:
Press 's' to save. File saved as: `tracking_<timestamp>.jpg`

---

## 📊 PART C - PERFORMANCE ANALYSIS

### Generate Analysis Tables:

```bash
python performance_analysis.py
```

### Tables Generated:

**1. Performance Analysis Table:**
- Compares different scenarios (single object, multiple objects, etc.)
- Shows FPS, tracking stability, ID switches
- Saved as: `performance_analysis_ilyas_khan.csv`

**2. Confidence Comparison Table:**
- Compares three confidence thresholds
- Shows detections, false positives, performance
- Saved as: `confidence_comparison_ilyas_khan.csv`

**3. FPS Measurement Table:**
- Detailed FPS measurements across multiple runs
- Shows detection vs tracking performance
- Saved as: `fps_measurements_ilyas_khan.csv`

### How to Fill Tables with Your Data:

1. **Run tests** using Part A and Part B
2. **Note down** FPS and observations
3. **Edit** `performance_analysis.py`
4. **Replace** template values with your measurements
5. **Run** script to generate final tables

---

## 🧠 UNDERSTANDING THE CODE

### Main Components:

#### 1. ObjectDetectionTracking Class
The brain of the system. Handles detection, tracking, and visualization.

```python
detector = ObjectDetectionTracking(
    model_name='yolov8n.pt',        # Model to use
    confidence_threshold=0.5         # Minimum confidence
)
```

#### 2. Detection Method
```python
results, inference_time = detector.detect_objects(frame)
```
- Takes a frame from webcam
- Runs YOLO detection
- Returns detected objects and time taken

#### 3. Tracking Method
```python
results, inference_time = detector.track_objects(frame)
```
- Detects AND tracks objects
- Assigns unique IDs
- Maintains ID across frames

#### 4. Visualization Methods
```python
# For detection
annotated_frame = detector.draw_detections(frame, results)

# For tracking
annotated_frame = detector.draw_tracking(frame, results)
```
- Draws bounding boxes
- Adds labels and confidence scores
- Shows trajectories (for tracking)

---

## 🔍 CODE WALKTHROUGH

### Simple Detection Example:

```python
import cv2
from object_detection_tracking import ObjectDetectionTracking

# 1. Initialize detector
detector = ObjectDetectionTracking(confidence_threshold=0.5)

# 2. Open webcam
cap = cv2.VideoCapture(0)

# 3. Process frames
while True:
    ret, frame = cap.read()  # Read frame
    
    # 4. Detect objects
    results, time_taken = detector.detect_objects(frame)
    
    # 5. Draw boxes
    frame = detector.draw_detections(frame, results)
    
    # 6. Show result
    cv2.imshow('Detection', frame)
    
    # 7. Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 8. Cleanup
cap.release()
cv2.destroyAllWindows()
```

### What Each Line Does:

**Line 1-2**: Import required libraries
**Line 5**: Create detector object with 50% confidence threshold
**Line 8**: Open default webcam (0 = first webcam)
**Line 11**: Start infinite loop to process frames
**Line 12**: Read one frame from webcam
**Line 15**: Run YOLO detection on this frame
**Line 18**: Draw bounding boxes on frame
**Line 21**: Display the frame in a window
**Line 24-25**: Exit loop when 'q' is pressed
**Line 28-29**: Close webcam and windows

---

## 🎯 KEY CONCEPTS EXPLAINED

### 1. Bounding Box
A rectangle around a detected object.
```
Format: [x1, y1, x2, y2]
x1, y1 = top-left corner
x2, y2 = bottom-right corner
```

### 2. Confidence Score
How sure the model is about the detection (0.0 to 1.0).
```
0.95 = 95% confident it's a person
0.50 = 50% confident (uncertain)
0.15 = 15% confident (likely wrong)
```

### 3. Class
The type of object detected.
```
Examples: person, car, dog, cell phone, laptop
```

### 4. FPS (Frames Per Second)
How many frames processed per second.
```
30 FPS = Real-time (smooth)
15 FPS = Noticeable lag
5 FPS = Very slow
```

### 5. Inference Time
Time taken to process one frame.
```
33ms = 30 FPS (1000ms / 30 = 33ms)
50ms = 20 FPS
100ms = 10 FPS
```

### 6. Tracking ID
Unique number assigned to each tracked object.
```
ID:1 = First object detected
ID:2 = Second object
Same ID across frames = same object
```

---

## 📝 TAKING SCREENSHOTS

### During Detection/Tracking:

1. **Press 's'** when you see good results
2. **File is saved** automatically with timestamp
3. **Console shows** filename: `detection_conf0.5_1234567890.jpg`

### What to Capture:

**For Part A (Detection):**
- ✅ Multiple objects detected
- ✅ Clear bounding boxes and labels
- ✅ FPS and inference time visible

**For Part B (Tracking):**
- ✅ Multiple objects with different IDs
- ✅ Trajectory lines visible
- ✅ Different colored boxes for each ID

**For Confidence Experiment:**
- ✅ One screenshot for each threshold (0.25, 0.50, 0.75)
- ✅ Same scene to compare differences

---

## 🐛 TROUBLESHOOTING

### Problem: "Could not open webcam"

**Solutions:**
```python
# Try different camera index
cap = cv2.VideoCapture(1)  # Try 1, 2, 3...

# On Linux, try:
cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

# On Windows with multiple cameras:
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
```

### Problem: "No module named 'ultralytics'"

**Solution:**
```bash
pip install ultralytics
# or
pip3 install ultralytics
```

### Problem: Low FPS (below 10)

**Solutions:**
1. Use smaller model: `model_name='yolov8n.pt'` (fastest)
2. Reduce resolution:
```python
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```
3. Increase confidence threshold:
```python
detector = ObjectDetectionTracking(confidence_threshold=0.7)
```

### Problem: Model download fails

**Solution:**
```python
# Manually download model
from ultralytics import YOLO
model = YOLO('yolov8n.pt')  # This downloads automatically
```

### Problem: Too many false detections

**Solution:**
```python
# Increase confidence threshold
detector = ObjectDetectionTracking(confidence_threshold=0.7)
```

### Problem: Missing real objects

**Solution:**
```python
# Decrease confidence threshold
detector = ObjectDetectionTracking(confidence_threshold=0.3)
```

---

## 📊 EXPECTED PERFORMANCE

### Detection Only:
- **FPS**: 25-35 on average CPU
- **Inference**: 30-40ms per frame
- **Objects**: Can detect 80 different classes

### Detection + Tracking:
- **FPS**: 20-30 (slightly slower)
- **Inference**: 40-50ms per frame
- **ID Stability**: Good in simple scenes

### Hardware Impact:

| Hardware | Expected FPS |
|----------|--------------|
| CPU (Intel i5) | 15-25 |
| CPU (Intel i7) | 25-35 |
| GPU (GTX 1060) | 60-100 |
| GPU (RTX 3060) | 100-150 |

---

## 📚 WHAT YOU'LL LEARN

### Technical Skills:
✅ Real-time video processing with OpenCV
✅ Object detection with YOLO
✅ Object tracking algorithms
✅ Performance measurement and analysis
✅ Python programming for computer vision

### Concepts:
✅ How detection works
✅ Difference between detection and tracking
✅ Role of confidence thresholds
✅ Why ID switching happens
✅ Real-time performance optimization

---

## 📦 PROJECT STRUCTURE

```
project/
│
├── object_detection_tracking.py    # Main code (Part A & B)
├── performance_analysis.py         # Analysis script (Part C)
├── CONCEPTUAL_ANSWERS.md          # Theory answers
├── README.md                       # This file
│
├── Screenshots/                    # Save your screenshots here
│   ├── detection_conf0.25_xxx.jpg
│   ├── detection_conf0.50_xxx.jpg
│   ├── detection_conf0.75_xxx.jpg
│   └── tracking_xxx.jpg
│
└── Results/                        # CSV files generated
    ├── performance_analysis_ilyas_khan.csv
    ├── confidence_comparison_ilyas_khan.csv
    └── fps_measurements_ilyas_khan.csv
```

---

## 🎓 SUBMISSION CHECKLIST

Before submitting, ensure you have:

### Code Files:
- [x] `object_detection_tracking.py`
- [x] `performance_analysis.py`
- [x] `CONCEPTUAL_ANSWERS.md`
- [x] `README.md`

### Screenshots:
- [x] Detection with confidence 0.25
- [x] Detection with confidence 0.50
- [x] Detection with confidence 0.75
- [x] Tracking with single object
- [x] Tracking with multiple objects
- [x] Tracking during occlusion

### Data Tables:
- [x] FPS measurement results
- [x] Confidence threshold comparison
- [x] Performance analysis table

### Documentation:
- [x] Answers to all 5 conceptual questions
- [x] Observations noted for each scenario
- [x] Name (Ilyas Khan) included in all files

---

## 💡 TIPS FOR BEST RESULTS

### For Detection:
1. **Good Lighting**: Detection works better with proper lighting
2. **Clear Objects**: Use common objects (phone, laptop, person, cup)
3. **Stable Camera**: Keep webcam steady for better FPS
4. **Distance**: Objects should be clearly visible, not too far

### For Tracking:
1. **Smooth Movement**: Move objects slowly for stable tracking
2. **Avoid Overlap**: Initially keep objects separated
3. **Test Occlusion**: Gradually introduce overlapping
4. **Multiple Runs**: Test each scenario multiple times

### For Screenshots:
1. **Wait for Stability**: Let FPS stabilize before capturing
2. **Clear View**: Ensure all information is visible
3. **Good Examples**: Show meaningful scenarios
4. **Name Screenshots**: Rename files descriptively

---

## 🚀 ADVANCED USAGE

### Use Different YOLO Models:

```python
# Faster but less accurate
detector = ObjectDetectionTracking(model_name='yolov8n.pt')

# Balanced
detector = ObjectDetectionTracking(model_name='yolov8s.pt')

# More accurate but slower
detector = ObjectDetectionTracking(model_name='yolov8m.pt')
```

### Process Video File Instead of Webcam:

```python
# In the code, replace:
cap = cv2.VideoCapture(0)

# With:
cap = cv2.VideoCapture('video.mp4')
```

### Save Output Video:

```python
# Add after cap = cv2.VideoCapture(0):
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, 20.0, (640, 480))

# In the loop, after drawing:
out.write(annotated_frame)

# At the end:
out.release()
```

---

## 📞 NEED HELP?

### Common Questions:

**Q: How do I know if it's working?**
A: You should see bounding boxes around objects in the webcam feed.

**Q: What objects can it detect?**
A: 80 classes including: person, car, dog, cat, phone, laptop, cup, etc.

**Q: Why is my FPS low?**
A: Use yolov8n.pt model, reduce resolution, or increase confidence threshold.

**Q: Why do IDs keep changing?**
A: This happens during occlusion or fast movement - it's normal and expected.

**Q: Can I use this without a GPU?**
A: Yes! YOLOv8n works fine on CPU, though slower than GPU.

---

## 🎯 LEARNING OBJECTIVES ACHIEVED

After completing this assignment, you will understand:

✅ **Object Detection**: How YOLO detects objects in images
✅ **Real-time Processing**: How to process video streams efficiently  
✅ **Object Tracking**: How objects are tracked across frames
✅ **Performance Metrics**: How to measure FPS and inference time
✅ **Parameter Tuning**: Impact of confidence thresholds
✅ **Practical Challenges**: Occlusion, ID switching, lighting issues

---

**Student: Ilyas Khan**
**Assignment: Real-Time Object Detection & Tracking**
**Date: February 2026**

---

**Good luck with your assignment! 🚀**
