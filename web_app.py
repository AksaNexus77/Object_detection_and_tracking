"""
Real-Time Object Detection & Tracking - Web Application
Student: Akbar Ali

A web-based interface accessible through browser.
"""

from flask import Flask, render_template, Response, request, jsonify
import cv2
import numpy as np
from ultralytics import YOLO
import json
import time
from collections import defaultdict

app = Flask(__name__)

# Global variables
model = None
cap = None
is_running = False
mode = "detection"
confidence_threshold = 0.5
track_history = defaultdict(lambda: [])
stats = {
    'fps': 0,
    'inference_time': 0,
    'objects': 0,
    'frames': 0
}


def load_model():
    """Load YOLO model"""
    global model
    if model is None:
        model = YOLO('yolov8n.pt')
    return model


def get_color_for_id(track_id):
    """Get consistent color for tracking ID"""
    np.random.seed(track_id)
    color = tuple(map(int, np.random.randint(0, 255, 3)))
    return color


def draw_detections(frame, results):
    """Draw detection boxes on frame"""
    annotated_frame = frame.copy()
    num_objects = 0
    
    for result in results:
        boxes = result.boxes
        
        if boxes is None:
            continue
        
        num_objects = len(boxes)
        
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            
            # Draw box
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            
            # Draw label
            label = f"{class_name}: {confidence:.2f}"
            (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(annotated_frame, (x1, y1 - h - 10), (x1 + w, y1), (0, 255, 0), -1)
            cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    
    return annotated_frame, num_objects


def draw_tracking(frame, results):
    """Draw tracking boxes and trajectories"""
    global track_history
    annotated_frame = frame.copy()
    num_objects = 0
    
    for result in results:
        boxes = result.boxes
        
        if boxes is None or boxes.id is None:
            continue
        
        num_objects = len(boxes.id)
        
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            track_id = int(box.id[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            
            # Track center
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2
            
            track_history[track_id].append((center_x, center_y))
            if len(track_history[track_id]) > 30:
                track_history[track_id].pop(0)
            
            # Draw trajectory
            points = np.array(track_history[track_id], dtype=np.int32)
            if len(points) > 1:
                cv2.polylines(annotated_frame, [points], False, (230, 230, 230), 2)
            
            # Color based on ID
            color = get_color_for_id(track_id)
            
            # Draw box
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
            
            # Draw label
            label = f"ID:{track_id} {class_name}: {confidence:.2f}"
            (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(annotated_frame, (x1, y1 - h - 10), (x1 + w, y1), color, -1)
            cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    return annotated_frame, num_objects


def generate_frames():
    """Generate video frames"""
    global cap, is_running, mode, confidence_threshold, stats
    
    while is_running:
        if cap is None or not cap.isOpened():
            break
        
        start_time = time.time()
        
        ret, frame = cap.read()
        if not ret:
            break
        
        # Process frame
        if mode == "detection":
            results = model(frame, conf=confidence_threshold, verbose=False)
            annotated_frame, num_objects = draw_detections(frame, results)
        else:
            results = model.track(frame, conf=confidence_threshold, persist=True, verbose=False)
            annotated_frame, num_objects = draw_tracking(frame, results)
        
        # Calculate metrics
        inference_time = time.time() - start_time
        fps = 1.0 / inference_time if inference_time > 0 else 0
        
        # Update stats
        stats['fps'] = fps
        stats['inference_time'] = inference_time * 1000
        stats['objects'] = num_objects
        stats['frames'] += 1
        
        # Add stats to frame
        cv2.putText(annotated_frame, f"FPS: {fps:.1f}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(annotated_frame, f"Objects: {num_objects}", (10, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(annotated_frame, f"Mode: {mode.title()}", (10, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Encode frame
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    """Video streaming route"""
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/start', methods=['POST'])
def start():
    """Start detection/tracking"""
    global cap, is_running, mode, confidence_threshold, stats
    
    data = request.json
    mode = data.get('mode', 'detection')
    confidence_threshold = float(data.get('confidence', 0.5))
    camera_index = int(data.get('camera', 0))
    
    # Load model
    load_model()
    
    # Open camera
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        return jsonify({'status': 'error', 'message': 'Could not open camera'})
    
    # Reset stats
    stats = {'fps': 0, 'inference_time': 0, 'objects': 0, 'frames': 0}
    track_history.clear()
    
    is_running = True
    
    return jsonify({'status': 'success', 'message': 'Started successfully'})


@app.route('/stop', methods=['POST'])
def stop():
    """Stop detection/tracking"""
    global cap, is_running
    
    is_running = False
    
    if cap is not None:
        cap.release()
        cap = None
    
    return jsonify({'status': 'success', 'message': 'Stopped successfully'})


@app.route('/stats')
def get_stats():
    """Get current statistics"""
    return jsonify(stats)


@app.route('/update_settings', methods=['POST'])
def update_settings():
    """Update settings"""
    global mode, confidence_threshold
    
    data = request.json
    
    if 'mode' in data:
        mode = data['mode']
    
    if 'confidence' in data:
        confidence_threshold = float(data['confidence'])
    
    return jsonify({'status': 'success'})


# HTML Template (save as templates/index.html)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Object Detection & Tracking - Ilyas Khan</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1e1e1e 0%, #2d2d2d 100%);
            color: white;
            min-height: 100vh;
        }
        
        .header {
            background: linear-gradient(135deg, #0d47a1 0%, #1976d2 100%);
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.3);
        }
        
        .header h1 {
            font-size: 2em;
            margin-bottom: 5px;
        }
        
        .header p {
            color: #90caf9;
            font-size: 1.1em;
        }
        
        .container {
            max-width: 1400px;
            margin: 20px auto;
            padding: 0 20px;
            display: grid;
            grid-template-columns: 350px 1fr;
            gap: 20px;
        }
        
        .panel {
            background: #2d2d2d;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }
        
        .panel h2 {
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #424242;
        }
        
        .control-group {
            margin-bottom: 25px;
        }
        
        .control-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #aaaaaa;
        }
        
        .radio-group {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        
        .radio-option {
            display: flex;
            align-items: center;
            padding: 10px;
            background: #424242;
            border-radius: 5px;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        .radio-option:hover {
            background: #4caf50;
        }
        
        .radio-option input {
            margin-right: 10px;
        }
        
        .slider {
            width: 100%;
            height: 8px;
            border-radius: 5px;
            background: #424242;
            outline: none;
            -webkit-appearance: none;
        }
        
        .slider::-webkit-slider-thumb {
            -webkit-appearance: none;
            appearance: none;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: #4caf50;
            cursor: pointer;
        }
        
        .slider::-moz-range-thumb {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: #4caf50;
            cursor: pointer;
        }
        
        .value-display {
            text-align: center;
            font-size: 1.5em;
            font-weight: bold;
            color: #4caf50;
            margin: 10px 0;
        }
        
        .preset-buttons {
            display: flex;
            gap: 10px;
            margin-top: 10px;
        }
        
        .preset-btn {
            flex: 1;
            padding: 8px;
            background: #424242;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        .preset-btn:hover {
            background: #4caf50;
        }
        
        select {
            width: 100%;
            padding: 10px;
            background: #424242;
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 1em;
        }
        
        button {
            width: 100%;
            padding: 15px;
            font-size: 1.1em;
            font-weight: bold;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            margin-bottom: 10px;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.3);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        .start-btn {
            background: #4caf50;
            color: white;
        }
        
        .stop-btn {
            background: #f44336;
            color: white;
        }
        
        .screenshot-btn {
            background: #2196f3;
            color: white;
        }
        
        .reset-btn {
            background: #ff9800;
            color: white;
        }
        
        .video-panel {
            display: flex;
            flex-direction: column;
        }
        
        .video-container {
            background: #000;
            border-radius: 10px;
            overflow: hidden;
            margin-bottom: 20px;
            min-height: 480px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .video-container img {
            width: 100%;
            height: auto;
            display: block;
        }
        
        .placeholder {
            color: #666;
            font-size: 1.5em;
            text-align: center;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
        }
        
        .stat-card {
            background: #1e1e1e;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border: 2px solid #424242;
        }
        
        .stat-label {
            color: #aaaaaa;
            font-size: 0.9em;
            margin-bottom: 5px;
        }
        
        .stat-value {
            font-size: 1.8em;
            font-weight: bold;
        }
        
        .stat-value.fps { color: #4caf50; }
        .stat-value.inference { color: #2196f3; }
        .stat-value.objects { color: #ff9800; }
        .stat-value.frames { color: #9c27b0; }
        
        .info-box {
            background: #1e1e1e;
            padding: 15px;
            border-radius: 8px;
            margin-top: 20px;
            border-left: 4px solid #2196f3;
        }
        
        .info-box h3 {
            margin-bottom: 10px;
            color: #2196f3;
        }
        
        .info-box ul {
            list-style: none;
            padding-left: 0;
        }
        
        .info-box li {
            padding: 5px 0;
            color: #aaaaaa;
        }
        
        @media (max-width: 1200px) {
            .container {
                grid-template-columns: 1fr;
            }
            
            .stats-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🎥 Real-Time Object Detection & Tracking</h1>
        <p>Student: Ilyas Khan</p>
    </div>
    
    <div class="container">
        <!-- Control Panel -->
        <div class="panel">
            <h2>⚙️ Control Panel</h2>
            
            <div class="control-group">
                <label>Mode Selection</label>
                <div class="radio-group">
                    <label class="radio-option">
                        <input type="radio" name="mode" value="detection" checked>
                        Object Detection
                    </label>
                    <label class="radio-option">
                        <input type="radio" name="mode" value="tracking">
                        Object Tracking
                    </label>
                </div>
            </div>
            
            <div class="control-group">
                <label>Confidence Threshold</label>
                <div class="value-display" id="confValue">0.50</div>
                <input type="range" class="slider" id="confSlider" 
                       min="0.1" max="0.9" step="0.05" value="0.5">
                <div class="preset-buttons">
                    <button class="preset-btn" onclick="setConfidence(0.25)">Low</button>
                    <button class="preset-btn" onclick="setConfidence(0.50)">Medium</button>
                    <button class="preset-btn" onclick="setConfidence(0.75)">High</button>
                </div>
            </div>
            
            <div class="control-group">
                <label>Camera Selection</label>
                <select id="cameraSelect">
                    <option value="0">Camera 0 (Default)</option>
                    <option value="1">Camera 1</option>
                    <option value="2">Camera 2</option>
                </select>
            </div>
            
            <div class="control-group">
                <button class="start-btn" onclick="startProcessing()">▶ Start</button>
                <button class="stop-btn" onclick="stopProcessing()">⬛ Stop</button>
                <button class="screenshot-btn" onclick="takeScreenshot()">📷 Screenshot</button>
                <button class="reset-btn" onclick="resetStats()">🔄 Reset Stats</button>
            </div>
            
            <div class="info-box">
                <h3>ℹ️ Information</h3>
                <ul>
                    <li>• Click Start to begin detection/tracking</li>
                    <li>• Adjust confidence for better results</li>
                    <li>• Good lighting improves accuracy</li>
                    <li>• Use tracking for moving objects</li>
                </ul>
            </div>
        </div>
        
        <!-- Video & Stats Panel -->
        <div class="video-panel">
            <div class="panel">
                <h2>📺 Live Feed</h2>
                <div class="video-container" id="videoContainer">
                    <div class="placeholder">
                        Click 'Start' to begin<br>👆
                    </div>
                </div>
            </div>
            
            <div class="panel">
                <h2>📊 Performance Statistics</h2>
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-label">FPS</div>
                        <div class="stat-value fps" id="fpsValue">0.0</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Inference</div>
                        <div class="stat-value inference" id="inferenceValue">0 ms</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Objects</div>
                        <div class="stat-value objects" id="objectsValue">0</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">Frames</div>
                        <div class="stat-value frames" id="framesValue">0</div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let isRunning = false;
        let statsInterval = null;
        
        // Update confidence display
        document.getElementById('confSlider').oninput = function() {
            document.getElementById('confValue').textContent = parseFloat(this.value).toFixed(2);
        }
        
        function setConfidence(value) {
            document.getElementById('confSlider').value = value;
            document.getElementById('confValue').textContent = value.toFixed(2);
        }
        
        function getMode() {
            return document.querySelector('input[name="mode"]:checked').value;
        }
        
        function getConfidence() {
            return parseFloat(document.getElementById('confSlider').value);
        }
        
        function getCamera() {
            return document.getElementById('cameraSelect').value;
        }
        
        async function startProcessing() {
            if (isRunning) return;
            
            const mode = getMode();
            const confidence = getConfidence();
            const camera = getCamera();
            
            try {
                const response = await fetch('/start', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({mode, confidence, camera})
                });
                
                const data = await response.json();
                
                if (data.status === 'success') {
                    isRunning = true;
                    document.getElementById('videoContainer').innerHTML = 
                        '<img src="/video_feed" style="width: 100%;">';
                    
                    // Start updating stats
                    statsInterval = setInterval(updateStats, 500);
                } else {
                    alert('Error: ' + data.message);
                }
            } catch (error) {
                alert('Failed to start: ' + error);
            }
        }
        
        async function stopProcessing() {
            if (!isRunning) return;
            
            try {
                await fetch('/stop', {method: 'POST'});
                isRunning = false;
                document.getElementById('videoContainer').innerHTML = 
                    '<div class="placeholder">Stopped<br>Click Start to resume</div>';
                
                if (statsInterval) {
                    clearInterval(statsInterval);
                    statsInterval = null;
                }
            } catch (error) {
                alert('Failed to stop: ' + error);
            }
        }
        
        async function updateStats() {
            try {
                const response = await fetch('/stats');
                const stats = await response.json();
                
                document.getElementById('fpsValue').textContent = stats.fps.toFixed(1);
                document.getElementById('inferenceValue').textContent = 
                    Math.round(stats.inference_time) + ' ms';
                document.getElementById('objectsValue').textContent = stats.objects;
                document.getElementById('framesValue').textContent = stats.frames;
            } catch (error) {
                console.error('Failed to update stats:', error);
            }
        }
        
        function takeScreenshot() {
            if (!isRunning) {
                alert('Please start detection/tracking first');
                return;
            }
            alert('Screenshot functionality requires additional implementation.\nPress your browser\'s screenshot tool or Print Screen key.');
        }
        
        function resetStats() {
            if (!isRunning) {
                document.getElementById('fpsValue').textContent = '0.0';
                document.getElementById('inferenceValue').textContent = '0 ms';
                document.getElementById('objectsValue').textContent = '0';
                document.getElementById('framesValue').textContent = '0';
            }
        }
    </script>
</body>
</html>
'''


if __name__ == '__main__':
    # Create templates directory and save HTML
    import os
    os.makedirs('templates', exist_ok=True)
    with open('templates/index.html', 'w') as f:
        f.write(HTML_TEMPLATE)
    
    print("="*60)
    print("Real-Time Object Detection & Tracking - Web Interface")
    print("Student: Ilyas Khan")
    print("="*60)
    print("\nStarting web server...")
    print("Open your browser and go to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    print("="*60)
    
    app.run(debug=False, host='0.0.0.0', port=5000)
