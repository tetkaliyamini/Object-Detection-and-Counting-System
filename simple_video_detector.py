"""
Simple Video Object Detection - Just upload videos and detect objects!
"""

import cv2
import numpy as np
from ultralytics import YOLO
import time
from collections import defaultdict, deque
import os

class SimpleVideoDetector:
    def __init__(self, model_path="yolov8n.pt", confidence_threshold=0.5):
        """Initialize with pre-trained YOLO model"""
        print(f"Loading model: {model_path}")
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        
        # Get class names from COCO dataset
        self.class_names = self.model.names
        print(f"Model loaded! Can detect {len(self.class_names)} object types")
        
        # Object counting
        self.frame_counts = defaultdict(int)
        self.total_counts = defaultdict(int)
        self.fps_counter = deque(maxlen=30)
        
        # Colors for different classes
        np.random.seed(42)
        self.colors = {}
        for class_id in self.class_names.keys():
            self.colors[class_id] = tuple(map(int, np.random.randint(0, 255, 3)))
    
    def detect_objects(self, frame):
        """Detect objects in frame"""
        results = self.model(frame, conf=self.confidence_threshold, verbose=False)
        
        detections = []
        current_counts = defaultdict(int)
        
        if results[0].boxes is not None:
            boxes = results[0].boxes.xyxy.cpu().numpy()
            confidences = results[0].boxes.conf.cpu().numpy()
            class_ids = results[0].boxes.cls.cpu().numpy().astype(int)
            
            for box, conf, class_id in zip(boxes, confidences, class_ids):
                x1, y1, x2, y2 = box.astype(int)
                class_name = self.class_names[class_id]
                
                detections.append({
                    'bbox': (x1, y1, x2, y2),
                    'confidence': conf,
                    'class_id': class_id,
                    'class_name': class_name
                })
                
                current_counts[class_name] += 1
        
        # Update counts
        self.frame_counts = current_counts
        for class_name, count in current_counts.items():
            self.total_counts[class_name] = max(self.total_counts[class_name], count)
        
        return detections
    
    def draw_detections(self, frame, detections):
        """Draw bounding boxes and labels"""
        for detection in detections:
            x1, y1, x2, y2 = detection['bbox']
            conf = detection['confidence']
            class_id = detection['class_id']
            class_name = detection['class_name']
            
            # Get color
            color = self.colors[class_id]
            
            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            
            # Draw label
            label = f"{class_name}: {conf:.2f}"
            label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
            
            # Label background
            cv2.rectangle(
                frame, 
                (x1, y1 - label_size[1] - 10), 
                (x1 + label_size[0], y1), 
                color, 
                -1
            )
            
            # Label text
            cv2.putText(
                frame, 
                label, 
                (x1, y1 - 5), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.6, 
                (255, 255, 255), 
                2
            )
        
        return frame
    
    def draw_info_panel(self, frame):
        """Draw information panel"""
        height, width = frame.shape[:2]
        
        # Create overlay
        overlay = frame.copy()
        panel_height = min(250, height - 20)
        cv2.rectangle(overlay, (10, 10), (400, panel_height), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)
        
        # Title
        cv2.putText(frame, "OBJECT DETECTION SYSTEM", (20, 35), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        # FPS
        if self.fps_counter:
            avg_fps = sum(self.fps_counter) / len(self.fps_counter)
            cv2.putText(frame, f"FPS: {avg_fps:.1f}", (20, 65), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        # Current frame counts
        y_offset = 95
        cv2.putText(frame, "CURRENT FRAME:", (20, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        y_offset += 25
        total_current = sum(self.frame_counts.values())
        cv2.putText(frame, f"Total Objects: {total_current}", (30, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        y_offset += 20
        for class_name, count in sorted(self.frame_counts.items()):
            if count > 0:
                cv2.putText(frame, f"{class_name}: {count}", (30, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 2)
                y_offset += 18
        
        # Max counts
        if self.total_counts:
            y_offset += 10
            cv2.putText(frame, "MAX DETECTED:", (20, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            y_offset += 25
            for class_name, count in sorted(self.total_counts.items()):
                if count > 0:
                    cv2.putText(frame, f"{class_name}: {count}", (30, y_offset), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 255, 100), 2)
                    y_offset += 18
    
    def process_video(self, video_path, output_path=None, display=True):
        """Process video file"""
        if not os.path.exists(video_path):
            print(f"Error: Video file {video_path} not found!")
            return
        
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"Error: Could not open video {video_path}")
            return
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"Processing: {video_path}")
        print(f"Resolution: {width}x{height}")
        print(f"FPS: {fps}, Total frames: {total_frames}")
        
        # Setup video writer
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
            print(f"Output will be saved to: {output_path}")
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_start_time = time.time()
            
            # Detect objects
            detections = self.detect_objects(frame)
            
            # Draw everything
            frame = self.draw_detections(frame, detections)
            self.draw_info_panel(frame)
            
            # Calculate FPS
            frame_time = time.time() - frame_start_time
            if frame_time > 0:
                self.fps_counter.append(1.0 / frame_time)
            
            # Save frame
            if output_path:
                out.write(frame)
            
            # Display
            if display:
                cv2.imshow('Object Detection - Press q to quit', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
            frame_count += 1
            if frame_count % 30 == 0:
                elapsed = time.time() - start_time
                progress = (frame_count / total_frames) * 100
                print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames})")
        
        # Cleanup
        cap.release()
        if output_path:
            out.release()
        cv2.destroyAllWindows()
        
        # Final statistics
        print(f"\nProcessing completed!")
        print(f"Final Statistics:")
        for class_name, count in sorted(self.total_counts.items()):
            print(f"   Max {class_name}: {count}")

def main():
    print("SIMPLE VIDEO OBJECT DETECTION")
    print("=" * 40)
    
    # Create directories
    os.makedirs("input_videos", exist_ok=True)
    os.makedirs("output_videos", exist_ok=True)
    
    # Download model if needed
    print("Loading YOLO model...")
    detector = SimpleVideoDetector("yolov8n.pt", confidence_threshold=0.5)
    
    # Check for input videos
    input_dir = "input_videos"
    video_files = [f for f in os.listdir(input_dir) 
                   if f.lower().endswith(('.mp4', '.avi', '.mov', '.mkv'))]
    
    if not video_files:
        print(f"\nNo videos found in {input_dir}/ folder!")
        print("Please add your video files to the input_videos/ folder")
        print("Supported formats: .mp4, .avi, .mov, .mkv")
        return
    
    print(f"\nFound {len(video_files)} video(s):")
    for i, video in enumerate(video_files):
        print(f"{i+1}. {video}")
    
    # Process each video
    for video_file in video_files:
        input_path = os.path.join(input_dir, video_file)
        output_filename = f"detected_{video_file}"
        output_path = os.path.join("output_videos", output_filename)
        
        print(f"\nProcessing: {video_file}")
        detector.process_video(input_path, output_path, display=True)
        print(f"Saved: {output_path}")
    
    print(f"\nAll videos processed!")
    print(f"Check the output_videos/ folder for results")

if __name__ == "__main__":
    main()
