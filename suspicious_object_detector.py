"""
Suspicious Object Detection System
====================================
Real-time detection of dangerous objects using YOLOv8

Author: Your Name
Date: 2026
"""

import cv2
import numpy as np
from ultralytics import YOLO
from datetime import datetime
import time

class SuspiciousObjectDetector:
    """
    Main class for detecting suspicious objects in video streams
    """
    
    def __init__(self, model_name='yolov8n.pt', confidence_threshold=0.5):
        """
        Initialize the detector
        
        Args:
            model_name: YOLOv8 model to use (yolov8n.pt is fastest)
            confidence_threshold: Minimum confidence for detection (0-1)
        """
        print("🚀 Initializing Suspicious Object Detector...")
        
        # Load YOLO model
        print(f"📦 Loading YOLO model: {model_name}")
        self.model = YOLO(model_name)
        
        # Configuration
        self.confidence_threshold = confidence_threshold
        
        # Suspicious objects we want to detect
        # YOLO can detect these from the COCO dataset
        self.suspicious_objects = {
            'knife': 'Knife Detected',
            'scissors': 'Scissors Detected',
            'bottle': 'Glass Bottle Detected',  # Could be used as weapon
            'baseball bat': 'Baseball Bat Detected',
            'sports ball': 'Thrown Object Detected'
            
        }
        
        # Alert system
        self.alert_cooldown = 3  # seconds between alerts
        self.last_alert_time = {}
        
        # Statistics
        self.frame_count = 0
        self.detection_count = 0
        
        print("✅ Detector initialized successfully!")
        print(f"🎯 Monitoring for: {list(self.suspicious_objects.keys())}")
        
    def detect_objects(self, frame):
        """
        Run YOLO detection on a frame
        
        Args:
            frame: OpenCV image frame
            
        Returns:
            results: YOLO detection results
        """
        # Run inference
        results = self.model(frame, conf=self.confidence_threshold, verbose=False)
        return results[0]  # Get first result (single image)
    
    def is_suspicious(self, class_name):
        """
        Check if detected object is suspicious
        
        Args:
            class_name: Name of detected object class
            
        Returns:
            bool: True if object is suspicious
        """
        return class_name.lower() in self.suspicious_objects
    
    def send_alert(self, object_name):
        """
        Send alert for suspicious object (with cooldown)
        
        Args:
            object_name: Name of suspicious object
        """
        current_time = time.time()
        
        # Check cooldown
        if object_name in self.last_alert_time:
            if current_time - self.last_alert_time[object_name] < self.alert_cooldown:
                return  # Still in cooldown
        
        # Update alert time
        self.last_alert_time[object_name] = current_time
        
        # Print alert
        timestamp = datetime.now().strftime("%H:%M:%S")
        alert_msg = self.suspicious_objects.get(object_name, "Unknown Object")
        
        print(f"⚠️  ALERT [{timestamp}]: {alert_msg}")
        self.detection_count += 1
        
        # Here you could add:
        # - Email notifications
        # - SMS alerts
        # - Database logging
        # - Sound alarm
    
    def draw_detections(self, frame, results):
        """
        Draw bounding boxes and labels on frame
        
        Args:
            frame: OpenCV image frame
            results: YOLO detection results
            
        Returns:
            annotated_frame: Frame with drawings
        """
        annotated_frame = frame.copy()
        
        # Get detections
        boxes = results.boxes
        
        for box in boxes:
            # Get box coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            
            # Get confidence and class
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            class_name = self.model.names[class_id]
            
            # Check if suspicious
            is_suspicious_obj = self.is_suspicious(class_name)
            
            # Choose color: RED for suspicious, GREEN for normal
            color = (0, 0, 255) if is_suspicious_obj else (0, 255, 0)
            thickness = 3 if is_suspicious_obj else 2
            
            # Draw bounding box
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, thickness)
            
            # Prepare label
            label = f"{class_name}: {confidence:.2f}"
            if is_suspicious_obj:
                label = f"⚠️ {label} ⚠️"
                # Send alert
                self.send_alert(class_name)
            
            # Draw label background
            label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            label_w, label_h = label_size
            cv2.rectangle(annotated_frame, 
                         (x1, y1 - label_h - 10), 
                         (x1 + label_w, y1), 
                         color, -1)
            
            # Draw label text
            cv2.putText(annotated_frame, label, 
                       (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 
                       0.6, (255, 255, 255), 2)
        
        return annotated_frame
    
    def add_info_panel(self, frame):
        """
        Add information panel to frame
        
        Args:
            frame: OpenCV image frame
            
        Returns:
            frame with info panel
        """
        h, w = frame.shape[:2]
        
        # Semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (400, 120), (0, 0, 0), -1)
        frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)
        
        # Add text
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame, "Suspicious Object Detector", (20, 35), font, 0.7, (0, 255, 255), 2)
        cv2.putText(frame, f"Frame: {self.frame_count}", (20, 60), font, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, f"Alerts: {self.detection_count}", (20, 85), font, 0.5, (255, 255, 255), 1)
        cv2.putText(frame, "Press 'q' to quit", (20, 105), font, 0.5, (255, 255, 255), 1)
        
        return frame
    
    def run(self, video_source=0):
        """
        Main detection loop
        
        Args:
            video_source: Camera index (0 for webcam) or video file path
        """
        print(f"\n📹 Starting video capture from source: {video_source}")
        
        # Open video capture
        cap = cv2.VideoCapture(video_source)
        
        if not cap.isOpened():
            print("❌ Error: Could not open video source")
            return
        
        print("✅ Video capture started successfully!")
        print("📺 Press 'q' to quit\n")
        
        # FPS calculation
        fps_start_time = time.time()
        fps_frame_count = 0
        current_fps = 0
        
        try:
            while True:
                # Read frame
                ret, frame = cap.read()
                
                if not ret:
                    print("❌ Failed to read frame")
                    break
                
                self.frame_count += 1
                fps_frame_count += 1
                
                # Calculate FPS every second
                if time.time() - fps_start_time > 1:
                    current_fps = fps_frame_count
                    fps_frame_count = 0
                    fps_start_time = time.time()
                
                # Detect objects
                results = self.detect_objects(frame)
                
                # Draw detections
                annotated_frame = self.draw_detections(frame, results)
                
                # Add info panel
                annotated_frame = self.add_info_panel(annotated_frame)
                
                # Add FPS
                cv2.putText(annotated_frame, f"FPS: {current_fps}", 
                           (annotated_frame.shape[1] - 120, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                
                # Display
                cv2.imshow('Suspicious Object Detection', annotated_frame)
                
                # Check for quit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    print("\n👋 Quitting...")
                    break
                    
        except KeyboardInterrupt:
            print("\n⚠️  Interrupted by user")
            
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            
            # Print statistics
            print("\n" + "="*50)
            print("📊 Session Statistics")
            print("="*50)
            print(f"Total Frames Processed: {self.frame_count}")
            print(f"Total Alerts Triggered: {self.detection_count}")
            print("="*50)


def main():
    """
    Main entry point
    """
    print("""
    ╔════════════════════════════════════════════╗
    ║  Suspicious Object Detection System       ║
    ║  Real-time AI-powered surveillance        ║
    ╚════════════════════════════════════════════╝
    """)
    
    # Create detector
    detector = SuspiciousObjectDetector(
        model_name='yolov8n.pt',  # Fastest model for beginners
        confidence_threshold=0.2   # 50% confidence minimum
    )
    
    # Run detection
    # Use 0 for webcam, or provide video file path
    detector.run(video_source=0)


if __name__ == "__main__":
    main()
