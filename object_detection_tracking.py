"""
Real-Time Object Detection & Tracking
Student: Akbar Ali

This script implements:
- Part A: Real-time object detection using YOLO
- Part B: Object tracking with unique IDs
- Part C: Performance analysis and measurements
"""

import cv2
import numpy as np
from ultralytics import YOLO
import time
from collections import defaultdict

class ObjectDetectionTracking:
    """
    Main class for object detection and tracking
    """
    
    def __init__(self, model_name='yolov8n.pt', confidence_threshold=0.5):
        """
        Initialize the detection and tracking system
        
        Args:
            model_name: YOLO model to use (yolov8n.pt is fastest)
            confidence_threshold: Minimum confidence for detections (0.0 to 1.0)
        """
        print(f"Loading YOLO model: {model_name}")
        self.model = YOLO(model_name)
        self.confidence_threshold = confidence_threshold
        
        # Performance tracking
        self.fps_list = []
        self.inference_times = []
        
        # Track history for visualization
        self.track_history = defaultdict(lambda: [])
        
    def detect_objects(self, frame):
        """
        Detect objects in a single frame
        
        Args:
            frame: Input image/frame
            
        Returns:
            results: YOLO detection results
            inference_time: Time taken for detection
        """
        start_time = time.time()
        
        # Run YOLO detection
        results = self.model(frame, conf=self.confidence_threshold, verbose=False)
        
        inference_time = time.time() - start_time
        self.inference_times.append(inference_time)
        
        return results, inference_time
    
    def track_objects(self, frame):
        """
        Detect and track objects with unique IDs
        
        Args:
            frame: Input image/frame
            
        Returns:
            results: YOLO tracking results
            inference_time: Time taken for detection + tracking
        """
        start_time = time.time()
        
        # Run YOLO tracking (built-in ByteTrack)
        results = self.model.track(frame, conf=self.confidence_threshold, 
                                   persist=True, verbose=False)
        
        inference_time = time.time() - start_time
        self.inference_times.append(inference_time)
        
        return results, inference_time
    
    def draw_detections(self, frame, results):
        """
        Draw bounding boxes, labels, and confidence scores on frame
        
        Args:
            frame: Input frame
            results: YOLO detection results
            
        Returns:
            annotated_frame: Frame with drawn bounding boxes
        """
        annotated_frame = frame.copy()
        
        for result in results:
            boxes = result.boxes
            
            for box in boxes:
                # Get bounding box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                
                # Get confidence and class
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                
                # Draw bounding box
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                # Create label with class name and confidence
                label = f"{class_name}: {confidence:.2f}"
                
                # Draw label background
                (label_width, label_height), _ = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                )
                cv2.rectangle(
                    annotated_frame, 
                    (x1, y1 - label_height - 10), 
                    (x1 + label_width, y1), 
                    (0, 255, 0), 
                    -1
                )
                
                # Draw label text
                cv2.putText(
                    annotated_frame, 
                    label, 
                    (x1, y1 - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    0.6, 
                    (0, 0, 0), 
                    2
                )
        
        return annotated_frame
    
    def draw_tracking(self, frame, results):
        """
        Draw bounding boxes with tracking IDs and trajectories
        
        Args:
            frame: Input frame
            results: YOLO tracking results
            
        Returns:
            annotated_frame: Frame with tracking visualization
        """
        annotated_frame = frame.copy()
        
        for result in results:
            boxes = result.boxes
            
            if boxes.id is None:
                continue
                
            for box in boxes:
                # Get bounding box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                
                # Get tracking ID, confidence, and class
                track_id = int(box.id[0])
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                
                # Calculate center point for trajectory
                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2
                
                # Store track history
                self.track_history[track_id].append((center_x, center_y))
                
                # Keep only last 30 points
                if len(self.track_history[track_id]) > 30:
                    self.track_history[track_id].pop(0)
                
                # Draw trajectory
                points = np.array(self.track_history[track_id], dtype=np.int32)
                if len(points) > 1:
                    cv2.polylines(annotated_frame, [points], False, (230, 230, 230), 2)
                
                # Draw bounding box with unique color based on ID
                color = self.get_color_for_id(track_id)
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
                
                # Create label with ID, class name, and confidence
                label = f"ID:{track_id} {class_name}: {confidence:.2f}"
                
                # Draw label background
                (label_width, label_height), _ = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                )
                cv2.rectangle(
                    annotated_frame, 
                    (x1, y1 - label_height - 10), 
                    (x1 + label_width, y1), 
                    color, 
                    -1
                )
                
                # Draw label text
                cv2.putText(
                    annotated_frame, 
                    label, 
                    (x1, y1 - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    0.6, 
                    (255, 255, 255), 
                    2
                )
        
        return annotated_frame
    
    def get_color_for_id(self, track_id):
        """
        Generate consistent color for each tracking ID
        
        Args:
            track_id: Unique tracking ID
            
        Returns:
            color: BGR color tuple
        """
        # Generate color based on ID
        np.random.seed(track_id)
        color = tuple(map(int, np.random.randint(0, 255, 3)))
        return color
    
    def calculate_fps(self, start_time):
        """
        Calculate and store FPS
        
        Args:
            start_time: Frame processing start time
            
        Returns:
            fps: Frames per second
        """
        fps = 1.0 / (time.time() - start_time)
        self.fps_list.append(fps)
        return fps
    
    def get_performance_stats(self):
        """
        Get average performance statistics
        
        Returns:
            Dictionary with performance metrics
        """
        avg_fps = np.mean(self.fps_list) if self.fps_list else 0
        avg_inference = np.mean(self.inference_times) if self.inference_times else 0
        
        return {
            'avg_fps': avg_fps,
            'avg_inference_time': avg_inference * 1000,  # Convert to ms
            'min_fps': np.min(self.fps_list) if self.fps_list else 0,
            'max_fps': np.max(self.fps_list) if self.fps_list else 0
        }
    
    def reset_stats(self):
        """Reset performance statistics"""
        self.fps_list = []
        self.inference_times = []
        self.track_history.clear()


def part_a_detection(confidence_threshold=0.5):
    """
    Part A: Real-time object detection from webcam
    
    Args:
        confidence_threshold: Minimum confidence for detections
    """
    print("\n" + "="*60)
    print("PART A: REAL-TIME OBJECT DETECTION")
    print(f"Confidence Threshold: {confidence_threshold}")
    print("="*60)
    print("Press 'q' to quit")
    print("Press 's' to save screenshot")
    print()
    
    # Initialize detector
    detector = ObjectDetectionTracking(confidence_threshold=confidence_threshold)
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return None
    
    frame_count = 0
    
    while True:
        frame_start = time.time()
        
        # Read frame
        ret, frame = cap.read()
        if not ret:
            break
        
        # Detect objects
        results, inference_time = detector.detect_objects(frame)
        
        # Draw detections
        annotated_frame = detector.draw_detections(frame, results)
        
        # Calculate FPS
        fps = detector.calculate_fps(frame_start)
        
        # Draw FPS and inference time
        cv2.putText(
            annotated_frame, 
            f"FPS: {fps:.2f}", 
            (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            1, 
            (0, 255, 0), 
            2
        )
        cv2.putText(
            annotated_frame, 
            f"Inference: {inference_time*1000:.2f}ms", 
            (10, 70), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            1, 
            (0, 255, 0), 
            2
        )
        cv2.putText(
            annotated_frame, 
            f"Confidence: {confidence_threshold}", 
            (10, 110), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            1, 
            (0, 255, 0), 
            2
        )
        
        # Display frame
        cv2.imshow('Object Detection - Ilyas Khan', annotated_frame)
        
        frame_count += 1
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            # Save screenshot
            filename = f"detection_conf{confidence_threshold}_{int(time.time())}.jpg"
            cv2.imwrite(filename, annotated_frame)
            print(f"Screenshot saved: {filename}")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    # Get performance stats
    stats = detector.get_performance_stats()
    
    print(f"\nProcessed {frame_count} frames")
    print(f"Average FPS: {stats['avg_fps']:.2f}")
    print(f"Average Inference Time: {stats['avg_inference_time']:.2f}ms")
    print(f"FPS Range: {stats['min_fps']:.2f} - {stats['max_fps']:.2f}")
    
    return stats


def part_b_tracking():
    """
    Part B: Real-time object tracking with unique IDs
    """
    print("\n" + "="*60)
    print("PART B: OBJECT TRACKING")
    print("="*60)
    print("Press 'q' to quit")
    print("Press 's' to save screenshot")
    print()
    print("Test cases:")
    print("1. Single object movement")
    print("2. Multiple objects in different directions")
    print("3. Occlusion (hide and show object)")
    print()
    
    # Initialize tracker
    tracker = ObjectDetectionTracking(confidence_threshold=0.5)
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return None
    
    frame_count = 0
    
    while True:
        frame_start = time.time()
        
        # Read frame
        ret, frame = cap.read()
        if not ret:
            break
        
        # Track objects
        results, inference_time = tracker.track_objects(frame)
        
        # Draw tracking
        annotated_frame = tracker.draw_tracking(frame, results)
        
        # Calculate FPS
        fps = tracker.calculate_fps(frame_start)
        
        # Count tracked objects
        num_objects = 0
        if results[0].boxes.id is not None:
            num_objects = len(results[0].boxes.id)
        
        # Draw FPS and info
        cv2.putText(
            annotated_frame, 
            f"FPS: {fps:.2f}", 
            (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            1, 
            (0, 255, 0), 
            2
        )
        cv2.putText(
            annotated_frame, 
            f"Inference: {inference_time*1000:.2f}ms", 
            (10, 70), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            1, 
            (0, 255, 0), 
            2
        )
        cv2.putText(
            annotated_frame, 
            f"Tracked Objects: {num_objects}", 
            (10, 110), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            1, 
            (0, 255, 0), 
            2
        )
        
        # Display frame
        cv2.imshow('Object Tracking - Ilyas Khan', annotated_frame)
        
        frame_count += 1
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            # Save screenshot
            filename = f"tracking_{int(time.time())}.jpg"
            cv2.imwrite(filename, annotated_frame)
            print(f"Screenshot saved: {filename}")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    # Get performance stats
    stats = tracker.get_performance_stats()
    
    print(f"\nProcessed {frame_count} frames")
    print(f"Average FPS: {stats['avg_fps']:.2f}")
    print(f"Average Inference Time: {stats['avg_inference_time']:.2f}ms")
    
    return stats


def confidence_threshold_experiment():
    """
    Run detection with different confidence thresholds
    """
    print("\n" + "="*60)
    print("CONFIDENCE THRESHOLD EXPERIMENT")
    print("="*60)
    
    thresholds = [0.25, 0.50, 0.75]
    results = {}
    
    for threshold in thresholds:
        print(f"\nTesting with confidence threshold: {threshold}")
        input("Press Enter to start (or Ctrl+C to skip)...")
        
        stats = part_a_detection(confidence_threshold=threshold)
        if stats:
            results[threshold] = stats
    
    # Display comparison
    print("\n" + "="*60)
    print("CONFIDENCE THRESHOLD COMPARISON")
    print("="*60)
    print(f"{'Threshold':<15} {'Avg FPS':<15} {'Avg Inference (ms)':<20}")
    print("-" * 50)
    
    for threshold, stats in results.items():
        print(f"{threshold:<15} {stats['avg_fps']:<15.2f} {stats['avg_inference_time']:<20.2f}")
    
    return results


def main_menu():
    """
    Main menu for the assignment
    """
    print("="*60)
    print("REAL-TIME OBJECT DETECTION & TRACKING")
    print("Student: Akbar Ali")
    print("="*60)
    print("\nSelect an option:")
    print("1. Part A - Real-time Detection (default confidence)")
    print("2. Part A - Confidence Threshold Experiment")
    print("3. Part B - Object Tracking")
    print("4. Run All Tests")
    print("5. Exit")
    print()
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == '1':
        part_a_detection()
    elif choice == '2':
        confidence_threshold_experiment()
    elif choice == '3':
        part_b_tracking()
    elif choice == '4':
        # Run all tests
        part_a_detection()
        confidence_threshold_experiment()
        part_b_tracking()
    elif choice == '5':
        print("Exiting...")
        return
    else:
        print("Invalid choice. Please try again.")
        main_menu()


if __name__ == "__main__":
    main_menu()
