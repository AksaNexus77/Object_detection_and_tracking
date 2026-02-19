# UI Applications Guide
## Student: Akbar Ali

---

## 🎨 TWO USER INTERFACES AVAILABLE

You now have **TWO** modern user interfaces to choose from:

1. **Desktop GUI Application** (Tkinter) - `gui_app.py`
2. **Web Browser Application** (Flask) - `web_app.py`

---

## 🖥️ OPTION 1: DESKTOP GUI APPLICATION

### Features:
✅ Modern dark theme interface
✅ Real-time video display
✅ Interactive controls (sliders, buttons)
✅ Live performance statistics
✅ Screenshot functionality
✅ Easy mode switching (Detection/Tracking)
✅ Confidence threshold adjustment
✅ Camera selection

### Installation:

```bash
# Install additional requirement
pip install Pillow

# All requirements together:
pip install opencv-python ultralytics numpy pandas tabulate Pillow
```

### How to Run:

```bash
python gui_app.py
```

### Using the Desktop GUI:

**1. Main Window:**
- Left panel: Controls
- Right panel: Video feed and statistics

**2. Controls:**
- **Mode Selection**: Choose Detection or Tracking
- **Confidence Slider**: Adjust from 0.1 to 0.9
- **Quick Presets**: Low (0.25), Medium (0.50), High (0.75)
- **Camera**: Select camera 0, 1, or 2
- **Start Button**: Begin processing
- **Stop Button**: Stop processing
- **Screenshot**: Save current frame
- **Reset Stats**: Clear all statistics

**3. Statistics Display:**
- **FPS**: Frames per second (green)
- **Inference**: Processing time in ms (blue)
- **Objects**: Number of detected objects (orange)
- **Frames**: Total frames processed (purple)

**4. Keyboard Shortcuts:**
- Close window to exit

---

## 🌐 OPTION 2: WEB BROWSER APPLICATION

### Features:
✅ Access from any browser
✅ Responsive design
✅ Beautiful gradient interface
✅ Real-time video streaming
✅ Live stats updates
✅ Easy to use controls
✅ Mobile-friendly

### Installation:

```bash
# Install Flask
pip install Flask

# All requirements together:
pip install opencv-python ultralytics numpy Flask
```

### How to Run:

```bash
python web_app.py
```

You'll see:
```
Starting web server...
Open your browser and go to: http://localhost:5000
```

### Access the Interface:

**On same computer:**
```
http://localhost:5000
```

**From another device on same network:**
```
http://YOUR_IP_ADDRESS:5000

Example: http://192.168.1.100:5000
```

To find your IP:
- **Windows**: `ipconfig` in command prompt
- **Mac/Linux**: `ifconfig` or `ip addr` in terminal

### Using the Web Interface:

**1. Control Panel (Left Side):**
- Mode selection (Detection/Tracking)
- Confidence threshold slider
- Preset buttons (Low/Medium/High)
- Camera selection dropdown
- Control buttons

**2. Video Feed (Right Side):**
- Live camera feed with detections/tracking
- Overlays show FPS, objects, and mode

**3. Performance Statistics:**
- Real-time stats updated every 500ms
- Color-coded metrics

**4. Buttons:**
- **▶ Start**: Begin processing
- **⬛ Stop**: Stop processing
- **📷 Screenshot**: Save frame (browser screenshot)
- **🔄 Reset Stats**: Clear statistics

---

## 📊 COMPARISON: DESKTOP vs WEB

| Feature | Desktop GUI | Web Interface |
|---------|-------------|---------------|
| **Installation** | Tkinter + Pillow | Flask |
| **Access** | Local only | Network accessible |
| **Performance** | Slightly faster | Network overhead |
| **Interface** | Native window | Browser-based |
| **Screenshot** | Built-in save | Browser screenshot |
| **Mobile** | No | Yes (responsive) |
| **Multiple users** | No | Yes (one at a time) |

---

## 🎯 WHICH ONE TO USE?

### Use Desktop GUI if:
✅ You want the fastest performance
✅ You're working on one computer
✅ You prefer native applications
✅ You want built-in screenshot saving

### Use Web Interface if:
✅ You want browser-based access
✅ You need to access from other devices
✅ You prefer web interfaces
✅ You want to show it to others remotely

---

## 🚀 QUICK START GUIDE

### For Desktop GUI:

```bash
# 1. Install requirements
pip install opencv-python ultralytics numpy Pillow

# 2. Run application
python gui_app.py

# 3. Use interface
# - Select mode (Detection/Tracking)
# - Adjust confidence if needed
# - Click Start
# - View live results
# - Click Screenshot to save
# - Click Stop when done
```

### For Web Interface:

```bash
# 1. Install requirements
pip install opencv-python ultralytics numpy Flask

# 2. Run application
python web_app.py

# 3. Open browser
# Go to: http://localhost:5000

# 4. Use interface
# - Select mode and confidence
# - Click Start
# - View live video feed
# - Click Stop when done
```

---

## 🎨 INTERFACE FEATURES EXPLAINED

### Mode Selection:

**Detection Mode:**
- Finds objects in each frame
- Shows bounding boxes with labels
- Displays class name and confidence
- No tracking IDs

**Tracking Mode:**
- Detects AND tracks objects
- Shows unique ID for each object
- Displays trajectory (path of movement)
- Maintains IDs across frames

### Confidence Threshold:

**Low (0.25):**
- Detects almost everything
- More false positives
- Good for finding all possible objects

**Medium (0.50):**
- Balanced detection
- Recommended for general use
- Good accuracy with reasonable speed

**High (0.75):**
- Only very confident detections
- Fewer false positives
- May miss some objects
- Fastest performance

### Camera Selection:

- **Camera 0**: Usually default webcam
- **Camera 1**: External USB camera
- **Camera 2**: Additional camera

If camera doesn't work, try different indexes.

---

## 💡 TIPS FOR BEST RESULTS

### General Tips:
1. **Good Lighting**: Ensure adequate lighting for better detection
2. **Clear View**: Keep objects in clear view of camera
3. **Stable Camera**: Mount camera or keep it steady
4. **Distance**: Objects should be clearly visible, not too far

### For Detection:
1. Start with confidence 0.50
2. Adjust based on results
3. Lower for more detections
4. Higher for fewer false positives

### For Tracking:
1. Start with slow movement
2. Test single object first
3. Then try multiple objects
4. Test occlusion (hiding objects)
5. Observe ID stability

### Performance Optimization:
1. Close other applications
2. Use good hardware (GPU if available)
3. Reduce camera resolution if slow
4. Increase confidence threshold

---

## 🐛 TROUBLESHOOTING

### Desktop GUI Issues:

**Problem: "No module named 'PIL'"**
```bash
pip install Pillow
```

**Problem: Window doesn't open**
- Make sure you have Tkinter installed (comes with Python)
- Try reinstalling Python with Tkinter support

**Problem: Slow performance**
- Close other applications
- Reduce camera resolution in code
- Use higher confidence threshold

### Web Interface Issues:

**Problem: "No module named 'flask'"**
```bash
pip install Flask
```

**Problem: "Address already in use"**
```bash
# Port 5000 is busy, edit web_app.py and change:
app.run(debug=False, host='0.0.0.0', port=5001)
```

**Problem: Can't access from other device**
- Check firewall settings
- Make sure both devices on same network
- Use correct IP address

**Problem: Video not showing**
- Check camera permissions
- Try different camera index
- Refresh browser page

### Common Issues (Both):

**Problem: "Could not open camera"**
- Camera might be in use by another app
- Try different camera index (0, 1, 2)
- Check camera permissions
- Restart computer if needed

**Problem: Low FPS**
- Use confidence threshold 0.6-0.8
- Close other applications
- Reduce camera resolution
- Use faster computer/GPU

---

## 📸 TAKING SCREENSHOTS

### Desktop GUI:
1. Click "📷 Screenshot" button
2. Choose save location
3. Enter filename
4. Click Save
5. Screenshot saved as JPG

### Web Interface:
1. Use browser's screenshot tool
2. Or use Print Screen key
3. Or use Snipping Tool (Windows)
4. Or use Screenshot app (Mac)

---

## 🎓 ASSIGNMENT USAGE

### For Part A (Detection):

**Desktop GUI:**
1. Select "Object Detection" mode
2. Set confidence to 0.25
3. Click Start
4. Observe and screenshot
5. Stop
6. Change confidence to 0.50, repeat
7. Change confidence to 0.75, repeat

**Web Interface:**
1. Same steps as desktop
2. Use browser screenshot
3. Note FPS and stats

### For Part B (Tracking):

**Both Interfaces:**
1. Select "Object Tracking" mode
2. Set confidence to 0.50
3. Click Start
4. Test scenarios:
   - Single object movement
   - Multiple objects
   - Occlusion (hide/show)
   - Fast movement
5. Screenshot each scenario
6. Note ID stability

### For Part C (Performance):

**Both Interfaces:**
1. Record stats for each scenario
2. Note FPS values
3. Count ID switches
4. Document observations
5. Compare different conditions

---

## 📝 FEATURES CHECKLIST

### Desktop GUI Features:
- [x] Mode selection (Detection/Tracking)
- [x] Confidence threshold slider
- [x] Quick preset buttons
- [x] Camera selection
- [x] Start/Stop controls
- [x] Screenshot with save dialog
- [x] Reset statistics
- [x] Real-time video display
- [x] Live FPS counter
- [x] Inference time display
- [x] Object count
- [x] Frame counter
- [x] Status bar
- [x] Modern dark theme
- [x] Color-coded statistics

### Web Interface Features:
- [x] Browser-based access
- [x] Responsive design
- [x] Mode selection
- [x] Confidence slider
- [x] Preset buttons
- [x] Camera dropdown
- [x] Start/Stop buttons
- [x] Real-time video streaming
- [x] Live stats updates
- [x] Beautiful gradient design
- [x] Color-coded metrics
- [x] Information panel
- [x] Mobile-friendly layout

---

## 🔐 SECURITY NOTES

### Web Interface:
- Default runs on all interfaces (0.0.0.0)
- Accessible on local network
- No authentication by default
- For public deployment, add security
- Consider using HTTPS for production

### Desktop GUI:
- Runs locally only
- No network exposure
- Safe for local use

---

## 🎉 CONCLUSION

You now have TWO professional interfaces:

1. **Desktop GUI** - Fast, native, feature-rich
2. **Web Interface** - Accessible, responsive, network-ready

Both are fully functional and ready to use for your assignment!

Choose the one that fits your needs best, or use both to demonstrate versatility!

---

**Student: Ilyas Khan**
**UI Applications for Real-Time Object Detection & Tracking**

Happy detecting and tracking! 🚀📹
