"""
Real-Time Object Detection & Tracking - GUI Application
Student: Akbar Ali

A modern graphical user interface for the detection and tracking system.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import cv2
from PIL import Image, ImageTk
import threading
import time
import numpy as np
from ultralytics import YOLO
from collections import defaultdict
import os


class DetectionTrackingGUI:
    """Main GUI Application for Object Detection and Tracking"""
    
    def __init__(self, root):
        """Initialize the GUI application"""
        self.root = root
        self.root.title("Real-Time Object Detection & Tracking - Akbar Ali")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1e1e1e')
        
        # Application state
        self.is_running = False
        self.mode = "detection"  # "detection" or "tracking"
        self.confidence_threshold = 0.5
        self.camera_index = 0
        self.cap = None
        self.model = None
        self.track_history = defaultdict(lambda: [])
        
        # Performance metrics
        self.fps_list = []
        self.inference_times = []
        self.detection_count = 0
        self.frame_count = 0
        
        # Setup UI
        self.setup_ui()
        
        # Load model in background
        self.load_model_async()
    
    def setup_ui(self):
        """Setup the user interface"""
        
        # Top Header
        self.create_header()
        
        # Main content area
        main_container = tk.Frame(self.root, bg='#1e1e1e')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_container, bg='#2d2d2d', width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        self.create_control_panel(left_panel)
        
        # Right panel - Video and stats
        right_panel = tk.Frame(main_container, bg='#1e1e1e')
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.create_video_panel(right_panel)
        self.create_stats_panel(right_panel)
        
        # Bottom status bar
        self.create_status_bar()
    
    def create_header(self):
        """Create header with title"""
        header = tk.Frame(self.root, bg='#0d47a1', height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title = tk.Label(
            header,
            text="Real-Time Object Detection & Tracking",
            font=('Arial', 24, 'bold'),
            bg='#0d47a1',
            fg='white'
        )
        title.pack(side=tk.LEFT, padx=20, pady=20)
        
        student = tk.Label(
            header,
            text="Student: Akbar Ali",
            font=('Arial', 14),
            bg='#0d47a1',
            fg='#90caf9'
        )
        student.pack(side=tk.RIGHT, padx=20, pady=20)
    
    def create_control_panel(self, parent):
        """Create control panel with all settings"""
        
        # Title
        tk.Label(
            parent,
            text="Control Panel",
            font=('Arial', 16, 'bold'),
            bg='#2d2d2d',
            fg='white'
        ).pack(pady=(20, 10))
        
        # Mode Selection
        mode_frame = tk.LabelFrame(
            parent,
            text="Mode Selection",
            font=('Arial', 12, 'bold'),
            bg='#2d2d2d',
            fg='white',
            bd=2
        )
        mode_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.mode_var = tk.StringVar(value="detection")
        
        tk.Radiobutton(
            mode_frame,
            text="Object Detection",
            variable=self.mode_var,
            value="detection",
            font=('Arial', 11),
            bg='#2d2d2d',
            fg='white',
            selectcolor='#424242',
            activebackground='#2d2d2d',
            activeforeground='white',
            command=self.on_mode_change
        ).pack(anchor=tk.W, padx=10, pady=5)
        
        tk.Radiobutton(
            mode_frame,
            text="Object Tracking",
            variable=self.mode_var,
            value="tracking",
            font=('Arial', 11),
            bg='#2d2d2d',
            fg='white',
            selectcolor='#424242',
            activebackground='#2d2d2d',
            activeforeground='white',
            command=self.on_mode_change
        ).pack(anchor=tk.W, padx=10, pady=5)
        
        # Confidence Threshold
        conf_frame = tk.LabelFrame(
            parent,
            text="Confidence Threshold",
            font=('Arial', 12, 'bold'),
            bg='#2d2d2d',
            fg='white',
            bd=2
        )
        conf_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.conf_var = tk.DoubleVar(value=0.5)
        self.conf_label = tk.Label(
            conf_frame,
            text="0.50",
            font=('Arial', 14, 'bold'),
            bg='#2d2d2d',
            fg='#4caf50'
        )
        self.conf_label.pack(pady=5)
        
        conf_slider = tk.Scale(
            conf_frame,
            from_=0.1,
            to=0.9,
            resolution=0.05,
            orient=tk.HORIZONTAL,
            variable=self.conf_var,
            command=self.on_confidence_change,
            bg='#2d2d2d',
            fg='white',
            troughcolor='#424242',
            activebackground='#4caf50',
            highlightthickness=0,
            length=280
        )
        conf_slider.pack(padx=10, pady=5)
        
        # Quick preset buttons
        preset_frame = tk.Frame(conf_frame, bg='#2d2d2d')
        preset_frame.pack(pady=5)
        
        for value, label in [(0.25, "Low"), (0.50, "Medium"), (0.75, "High")]:
            tk.Button(
                preset_frame,
                text=label,
                command=lambda v=value: self.set_confidence(v),
                bg='#424242',
                fg='white',
                font=('Arial', 9),
                relief=tk.FLAT,
                padx=10,
                pady=3
            ).pack(side=tk.LEFT, padx=5)
        
        # Camera Selection
        camera_frame = tk.LabelFrame(
            parent,
            text="Camera Selection",
            font=('Arial', 12, 'bold'),
            bg='#2d2d2d',
            fg='white',
            bd=2
        )
        camera_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.camera_var = tk.IntVar(value=0)
        
        camera_combo = ttk.Combobox(
            camera_frame,
            textvariable=self.camera_var,
            values=[0, 1, 2],
            state='readonly',
            font=('Arial', 11),
            width=25
        )
        camera_combo.pack(padx=10, pady=10)
        camera_combo.set(0)
        
        # Control Buttons
        button_frame = tk.Frame(parent, bg='#2d2d2d')
        button_frame.pack(fill=tk.X, padx=15, pady=20)
        
        self.start_button = tk.Button(
            button_frame,
            text="▶ Start",
            command=self.start_processing,
            bg='#4caf50',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        self.start_button.pack(fill=tk.X, pady=5)
        
        self.stop_button = tk.Button(
            button_frame,
            text="⬛ Stop",
            command=self.stop_processing,
            bg='#f44336',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2',
            state=tk.DISABLED
        )
        self.stop_button.pack(fill=tk.X, pady=5)
        
        self.screenshot_button = tk.Button(
            button_frame,
            text="📷 Screenshot",
            command=self.save_screenshot,
            bg='#2196f3',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        self.screenshot_button.pack(fill=tk.X, pady=5)
        
        # Reset Stats Button
        tk.Button(
            button_frame,
            text="🔄 Reset Stats",
            command=self.reset_stats,
            bg='#ff9800',
            fg='white',
            font=('Arial', 12, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2'
        ).pack(fill=tk.X, pady=5)
        
        # Info Section
        info_frame = tk.LabelFrame(
            parent,
            text="Information",
            font=('Arial', 12, 'bold'),
            bg='#2d2d2d',
            fg='white',
            bd=2
        )
        info_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        info_text = """
Controls:
• Start: Begin detection/tracking
• Stop: Stop processing
• Screenshot: Save current frame
• Reset: Clear statistics

Tips:
• Good lighting improves accuracy
• Keep objects in focus
• Use tracking for moving objects
• Adjust confidence for better results
        """
        
        tk.Label(
            info_frame,
            text=info_text,
            font=('Arial', 9),
            bg='#2d2d2d',
            fg='#aaaaaa',
            justify=tk.LEFT
        ).pack(padx=10, pady=10, anchor=tk.W)
    
    def create_video_panel(self, parent):
        """Create video display panel"""
        video_frame = tk.LabelFrame(
            parent,
            text="Live Feed",
            font=('Arial', 14, 'bold'),
            bg='#1e1e1e',
            fg='white',
            bd=2
        )
        video_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Video canvas
        self.canvas = tk.Canvas(
            video_frame,
            bg='#000000',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Placeholder text
        self.placeholder_text = self.canvas.create_text(
            400, 300,
            text="Click 'Start' to begin\n\n👆",
            font=('Arial', 24, 'bold'),
            fill='#666666'
        )
    
    def create_stats_panel(self, parent):
        """Create statistics display panel"""
        stats_frame = tk.LabelFrame(
            parent,
            text="Performance Statistics",
            font=('Arial', 14, 'bold'),
            bg='#1e1e1e',
            fg='white',
            bd=2
        )
        stats_frame.pack(fill=tk.X)
        
        # Stats grid
        grid_frame = tk.Frame(stats_frame, bg='#1e1e1e')
        grid_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Create stat displays
        self.stat_labels = {}
        stats = [
            ("FPS", "0.0", "#4caf50"),
            ("Inference", "0 ms", "#2196f3"),
            ("Objects", "0", "#ff9800"),
            ("Frames", "0", "#9c27b0")
        ]
        
        for i, (label, value, color) in enumerate(stats):
            frame = tk.Frame(grid_frame, bg='#2d2d2d', relief=tk.RAISED, bd=2)
            frame.grid(row=0, column=i, padx=5, pady=5, sticky='ew')
            grid_frame.columnconfigure(i, weight=1)
            
            tk.Label(
                frame,
                text=label,
                font=('Arial', 10),
                bg='#2d2d2d',
                fg='#aaaaaa'
            ).pack(pady=(8, 2))
            
            stat_value = tk.Label(
                frame,
                text=value,
                font=('Arial', 18, 'bold'),
                bg='#2d2d2d',
                fg=color
            )
            stat_value.pack(pady=(2, 8))
            
            self.stat_labels[label] = stat_value
    
    def create_status_bar(self):
        """Create bottom status bar"""
        self.status_bar = tk.Label(
            self.root,
            text="Ready | Model: Not Loaded | Status: Idle",
            font=('Arial', 10),
            bg='#424242',
            fg='white',
            anchor=tk.W,
            relief=tk.SUNKEN,
            padx=10,
            pady=5
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def load_model_async(self):
        """Load YOLO model in background thread"""
        def load():
            try:
                self.update_status("Loading YOLO model...")
                self.model = YOLO('yolov8n.pt')
                self.update_status("Ready | Model: YOLOv8n | Status: Idle")
            except Exception as e:
                self.update_status(f"Error loading model: {str(e)}")
                messagebox.showerror("Model Error", f"Failed to load YOLO model:\n{str(e)}")
        
        threading.Thread(target=load, daemon=True).start()
    
    def on_mode_change(self):
        """Handle mode change"""
        self.mode = self.mode_var.get()
        if self.is_running:
            messagebox.showinfo("Mode Changed", f"Mode changed to: {self.mode.title()}\nChanges will apply on next start.")
    
    def on_confidence_change(self, value):
        """Handle confidence threshold change"""
        self.confidence_threshold = float(value)
        self.conf_label.config(text=f"{self.confidence_threshold:.2f}")
    
    def set_confidence(self, value):
        """Set confidence to specific value"""
        self.conf_var.set(value)
        self.confidence_threshold = value
        self.conf_label.config(text=f"{value:.2f}")
    
    def start_processing(self):
        """Start video processing"""
        if self.model is None:
            messagebox.showwarning("Model Not Ready", "YOLO model is still loading. Please wait...")
            return
        
        if self.is_running:
            return
        
        # Open camera
        self.camera_index = self.camera_var.get()
        self.cap = cv2.VideoCapture(self.camera_index)
        
        if not self.cap.isOpened():
            messagebox.showerror("Camera Error", f"Could not open camera {self.camera_index}")
            return
        
        # Reset stats
        self.reset_stats()
        
        # Update UI
        self.is_running = True
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.canvas.delete(self.placeholder_text)
        
        # Start processing thread
        self.processing_thread = threading.Thread(target=self.process_video, daemon=True)
        self.processing_thread.start()
        
        mode_text = "Detection" if self.mode == "detection" else "Tracking"
        self.update_status(f"Running | Mode: {mode_text} | Confidence: {self.confidence_threshold:.2f}")
    
    def stop_processing(self):
        """Stop video processing"""
        self.is_running = False
        
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.update_status("Stopped | Ready to start")
    
    def process_video(self):
        """Main video processing loop"""
        while self.is_running:
            try:
                frame_start = time.time()
                
                ret, frame = self.cap.read()
                if not ret:
                    break
                
                # Process frame
                if self.mode == "detection":
                    results = self.model(frame, conf=self.confidence_threshold, verbose=False)
                    annotated_frame = self.draw_detections(frame, results)
                else:
                    results = self.model.track(frame, conf=self.confidence_threshold, 
                                              persist=True, verbose=False)
                    annotated_frame = self.draw_tracking(frame, results)
                
                # Calculate metrics
                inference_time = time.time() - frame_start
                fps = 1.0 / inference_time if inference_time > 0 else 0
                
                self.fps_list.append(fps)
                self.inference_times.append(inference_time)
                self.frame_count += 1
                
                # Count objects
                num_objects = len(results[0].boxes) if results[0].boxes is not None else 0
                
                # Update display
                self.display_frame(annotated_frame)
                self.update_stats(fps, inference_time, num_objects)
                
            except Exception as e:
                print(f"Processing error: {e}")
                break
        
        self.stop_processing()
    
    def draw_detections(self, frame, results):
        """Draw detection boxes on frame"""
        annotated_frame = frame.copy()
        
        for result in results:
            boxes = result.boxes
            
            if boxes is None:
                continue
            
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                
                # Draw box
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                # Draw label
                label = f"{class_name}: {confidence:.2f}"
                (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                cv2.rectangle(annotated_frame, (x1, y1 - h - 10), (x1 + w, y1), (0, 255, 0), -1)
                cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
        
        return annotated_frame
    
    def draw_tracking(self, frame, results):
        """Draw tracking boxes and trajectories"""
        annotated_frame = frame.copy()
        
        for result in results:
            boxes = result.boxes
            
            if boxes is None or boxes.id is None:
                continue
            
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                track_id = int(box.id[0])
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                
                # Track center
                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2
                
                self.track_history[track_id].append((center_x, center_y))
                if len(self.track_history[track_id]) > 30:
                    self.track_history[track_id].pop(0)
                
                # Draw trajectory
                points = np.array(self.track_history[track_id], dtype=np.int32)
                if len(points) > 1:
                    cv2.polylines(annotated_frame, [points], False, (230, 230, 230), 2)
                
                # Color based on ID
                color = self.get_color_for_id(track_id)
                
                # Draw box
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
                
                # Draw label
                label = f"ID:{track_id} {class_name}: {confidence:.2f}"
                (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                cv2.rectangle(annotated_frame, (x1, y1 - h - 10), (x1 + w, y1), color, -1)
                cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        return annotated_frame
    
    def get_color_for_id(self, track_id):
        """Get consistent color for tracking ID"""
        np.random.seed(track_id)
        color = tuple(map(int, np.random.randint(0, 255, 3)))
        return color
    
    def display_frame(self, frame):
        """Display frame on canvas"""
        # Resize frame to fit canvas
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width > 1 and canvas_height > 1:
            frame = cv2.resize(frame, (canvas_width, canvas_height))
        
        # Convert to PhotoImage
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        self.current_frame = frame  # Save for screenshot
        self.photo = ImageTk.PhotoImage(image=img)
        
        # Update canvas
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
    
    def update_stats(self, fps, inference_time, num_objects):
        """Update statistics display"""
        self.stat_labels["FPS"].config(text=f"{fps:.1f}")
        self.stat_labels["Inference"].config(text=f"{inference_time*1000:.0f} ms")
        self.stat_labels["Objects"].config(text=str(num_objects))
        self.stat_labels["Frames"].config(text=str(self.frame_count))
    
    def reset_stats(self):
        """Reset all statistics"""
        self.fps_list = []
        self.inference_times = []
        self.frame_count = 0
        self.track_history.clear()
        
        self.stat_labels["FPS"].config(text="0.0")
        self.stat_labels["Inference"].config(text="0 ms")
        self.stat_labels["Objects"].config(text="0")
        self.stat_labels["Frames"].config(text="0")
    
    def save_screenshot(self):
        """Save current frame as screenshot"""
        if not self.is_running or not hasattr(self, 'current_frame'):
            messagebox.showwarning("No Frame", "No frame to save. Please start detection/tracking first.")
            return
        
        # Generate filename
        timestamp = int(time.time())
        mode = self.mode
        conf = self.confidence_threshold
        filename = f"{mode}_conf{conf}_{timestamp}.jpg"
        
        # Ask user for save location
        filepath = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            initialfile=filename,
            filetypes=[("JPEG files", "*.jpg"), ("All files", "*.*")]
        )
        
        if filepath:
            cv2.imwrite(filepath, self.current_frame)
            messagebox.showinfo("Screenshot Saved", f"Screenshot saved to:\n{filepath}")
            self.update_status(f"Screenshot saved: {os.path.basename(filepath)}")
    
    def update_status(self, message):
        """Update status bar message"""
        self.status_bar.config(text=message)
    
    def on_closing(self):
        """Handle window close event"""
        if self.is_running:
            self.stop_processing()
        
        self.root.destroy()


def main():
    """Main entry point"""
    root = tk.Tk()
    app = DetectionTrackingGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
