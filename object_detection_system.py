"""
Real-time Object Detection and Counting System
Main application for detecting and counting objects in video feeds
"""

import cv2
import numpy as np
from ultralytics import YOLO
import time
from collections import defaultdict, deque
import argparse
import os

class ObjectDetectionSystem:
    def __init__(self, model_path, confidence_threshold=0.5, iou_threshold=0.45):
        """Initialize the object detection system"""
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        self.iou_threshold = iou_threshold
        
        # Object counting
        self.object_counts = defaultdict(int)
        self.total_detections = 0
        
        # Performance tracking
        self.fps_counter = deque(maxlen=30)
        
        # Colors for different classes (BGR format)
        self.colors = [
            (255, 0, 0),    # Blue
            (0, 255, 0),    # Green  
            (0, 0, 255),    # Red
            (255, 255, 0),  # Cyan
            (255, 0, 255),  # Magenta
            (0, 255, 255),  # Yellow
            (128, 0, 128),  # Purple
            (255, 165, 0),  # Orange
        ]
    
    def detect_objects(self, frame):
        """Detect objects in a single frame"""
        results = self.model(
            frame,
            conf=self.confidence_threshold,
            iou=self.iou_threshold,
            verbose=False
        )
        return results[0]
    
    def draw_detections(self, frame, results):
        """Draw bounding boxes and labels on the frame"""
        detections = []
        
        if results.boxes is not None:
            boxes = results.boxes.xyxy.cpu().numpy()
            confidences = results.boxes.conf.cpu().numpy()
            class_ids = results.boxes.cls.cpu().numpy().astype(int)
            
            for i, (box, conf, class_id) in enumerate(zip(boxes, confidences, class_ids)):
                x1, y1, x2, y2 = box.astype(int)
                
                # Get class name
                class_name = self.model.names[class_id]
                
                # Get color for this class
                color = self.colors[class_id % len(self.colors)]
                
                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                
                # Draw label background
                label = f"{class_name}: {conf:.2f}"
                label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
                cv2.rectangle(
                    frame, 
                    (x1, y1 - label_size[1] - 10), 
                    (x1 + label_size[0], y1), 
                    color, 
                    -1
                )
                
                # Draw label text
                cv2.putText(
                    frame, 
                    label, 
                    (x1, y1 - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    0.6, 
                    (255, 255, 255), 
                    2
                )
                
                detections.append({
                    'class_name': class_name,
                    'confidence': conf,
                    'bbox': (x1, y1, x2, y2)
                })
        
        return frame, detections
    
    def update_counts(self, detections):
        """Update object counts based on current detections"""
        # Reset counts for current frame
        current_counts = defaultdict(int)
        
        for detection in detections:
            current_counts[detection['class_name']] += 1
        
        # Update total counts (you might want to implement tracking for more accurate counting)
        self.object_counts = current_counts
        self.total_detections = sum(current_counts.values())
    
    def draw_info_panel(self, frame):
        """Draw information panel with counts and FPS"""
        height, width = frame.shape[:2]
        
        # Create semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (400, 150), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Draw title
        cv2.putText(frame, "Object Detection System", (20, 35), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Draw FPS
        if self.fps_counter:
            avg_fps = sum(self.fps_counter) / len(self.fps_counter)
            cv2.putText(frame, f"FPS: {avg_fps:.1f}", (20, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        # Draw object counts
        y_offset = 85
        cv2.putText(frame, f"Total Objects: {self.total_detections}", (20, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        y_offset += 25
        for class_name, count in self.object_counts.items():
            cv2.putText(frame, f"{class_name}: {count}", (20, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
            y_offset += 20
    
    def process_video(self, video_path, output_path=None, display=True):
        """Process video file"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"Error: Could not open video {video_path}")
            return
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"Processing video: {video_path}")
        print(f"Resolution: {width}x{height}, FPS: {fps}, Total frames: {total_frames}")
        
        # Setup video writer if output path is specified
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_start_time = time.time()
            
            # Detect objects
            results = self.detect_objects(frame)
            
            # Draw detections
            frame, detections = self.draw_detections(frame, results)
            
            # Update counts
            self.update_counts(detections)
            
            # Draw info panel
            self.draw_info_panel(frame)
            
            # Calculate FPS
            frame_time = time.time() - frame_start_time
            if frame_time > 0:
                self.fps_counter.append(1.0 / frame_time)
            
            # Write frame to output video
            if output_path:
                out.write(frame)
            
            # Display frame
            if display:
                cv2.imshow('Object Detection System', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
            frame_count += 1
            if frame_count % 30 == 0:
                elapsed_time = time.time() - start_time
                progress = (frame_count / total_frames) * 100
                print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames}) - "
                      f"Elapsed: {elapsed_time:.1f}s")
        
        # Cleanup
        cap.release()
        if output_path:
            out.release()
        cv2.destroyAllWindows()
        
        print(f"Video processing completed! Processed {frame_count} frames")
    
    def process_webcam(self, camera_index=0):
        """Process webcam feed"""
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            print(f"Error: Could not open camera {camera_index}")
            return
        
        print("Starting webcam detection. Press 'q' to quit.")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame from camera")
                break
            
            frame_start_time = time.time()
            
            # Detect objects
            results = self.detect_objects(frame)
            
            # Draw detections
            frame, detections = self.draw_detections(frame, results)
            
            # Update counts
            self.update_counts(detections)
            
            # Draw info panel
            self.draw_info_panel(frame)
            
            # Calculate FPS
            frame_time = time.time() - frame_start_time
            if frame_time > 0:
                self.fps_counter.append(1.0 / frame_time)
            
            # Display frame
            cv2.imshow('Object Detection System - Webcam', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()

def main():
    parser = argparse.ArgumentParser(description='Object Detection and Counting System')
    parser.add_argument('--model', type=str, required=True, 
                       help='Path to YOLO model file (.pt)')
    parser.add_argument('--source', type=str, default='webcam',
                       help='Video source: "webcam", camera index (0,1,2...), or video file path')
    parser.add_argument('--output', type=str, default=None,
                       help='Output video path (optional)')
    parser.add_argument('--conf', type=float, default=0.5,
                       help='Confidence threshold (0.0-1.0)')
    parser.add_argument('--iou', type=float, default=0.45,
                       help='IoU threshold for NMS (0.0-1.0)')
    parser.add_argument('--no-display', action='store_true',
                       help='Disable video display (useful for processing only)')
    
    args = parser.parse_args()
    
    # Check if model file exists
    if not os.path.exists(args.model):
        print(f"Error: Model file {args.model} not found!")
        print("Please train a model first or download a pre-trained YOLO model")
        return
    
    # Initialize detection system
    detector = ObjectDetectionSystem(
        model_path=args.model,
        confidence_threshold=args.conf,
        iou_threshold=args.iou
    )
    
    # Process based on source type
    if args.source == 'webcam':
        detector.process_webcam()
    elif args.source.isdigit():
        detector.process_webcam(int(args.source))
    else:
        if not os.path.exists(args.source):
            print(f"Error: Video file {args.source} not found!")
            return
        detector.process_video(args.source, args.output, not args.no_display)

if __name__ == "__main__":
    main()
