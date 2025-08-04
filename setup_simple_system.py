"""
Simple setup without Unicode characters
"""

import os
from ultralytics import YOLO
import cv2
import numpy as np

def setup_system():
    print("SETTING UP SIMPLE VIDEO DETECTION SYSTEM")
    print("=" * 50)
    
    # Create directories
    directories = ["input_videos", "output_videos", "sample_videos"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created: {directory}")
    
    # Download YOLO model
    print("\nDownloading YOLO model...")
    try:
        model = YOLO('yolov8n.pt')
        print("YOLO model ready!")
    except Exception as e:
        print(f"Error downloading model: {e}")
        return
    
    # Create sample video
    print("\nCreating sample video...")
    create_sample_video()
    
    # Create instructions
    create_instructions()
    
    print("\nSETUP COMPLETE!")
    print("=" * 50)
    print("NEXT STEPS:")
    print("1. Put your videos in input_videos/ folder")
    print("2. Run: python simple_video_detector.py")
    print("3. Check output_videos/ for results")

def create_sample_video():
    """Create a simple test video"""
    filename = "sample_videos/test_video.mp4"
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(filename, fourcc, 30, (640, 480))
    
    for frame_num in range(300):  # 10 seconds at 30fps
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        frame.fill(50)
        
        # Moving rectangle (simulating car)
        car_x = int((frame_num * 2) % 700) - 50
        if 0 < car_x < 590:
            cv2.rectangle(frame, (car_x, 300), (car_x + 100, 350), (0, 255, 255), -1)
            cv2.putText(frame, "CAR", (car_x + 30, 330), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
        
        # Moving circle (simulating person)
        person_x = int((frame_num * 1.5) % 700) - 30
        if 0 < person_x < 610:
            cv2.circle(frame, (person_x, 200), 30, (255, 0, 0), -1)
            cv2.putText(frame, "PERSON", (person_x - 25, 250), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        out.write(frame)
    
    out.release()
    print(f"Sample video created: {filename}")

def create_instructions():
    """Create instruction file"""
    instructions = """# VIDEO OBJECT DETECTION SYSTEM

## HOW TO USE:

1. PUT YOUR VIDEOS HERE:
   - Copy your video files to input_videos/ folder
   - Supported formats: .mp4, .avi, .mov, .mkv

2. RUN DETECTION:
   python simple_video_detector.py

3. GET RESULTS:
   - Processed videos will be in output_videos/ folder
   - Each video will have bounding boxes and object counts

## DETECTABLE OBJECTS:
person, bicycle, car, motorcycle, airplane, bus, train, truck,
boat, traffic light, fire hydrant, stop sign, parking meter, bench,
bird, cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe,
backpack, umbrella, handbag, tie, suitcase, frisbee, skis, snowboard,
sports ball, kite, baseball bat, baseball glove, skateboard, surfboard,
tennis racket, bottle, wine glass, cup, fork, knife, spoon, bowl,
banana, apple, sandwich, orange, broccoli, carrot, hot dog, pizza,
donut, cake, chair, couch, potted plant, bed, dining table, toilet,
tv, laptop, mouse, remote, keyboard, cell phone, microwave, oven,
toaster, sink, refrigerator, book, clock, vase, scissors, teddy bear,
hair drier, toothbrush

## CONTROLS:
- Press 'q' to quit video playback
- Videos are automatically saved to output_videos/

## FOLDER STRUCTURE:
input_videos/     <- Put your videos here
output_videos/    <- Processed videos appear here  
sample_videos/    <- Test video included
"""
    
    with open("README.txt", "w", encoding='utf-8') as f:
        f.write(instructions)
    
    print("Instructions created: README.txt")

if __name__ == "__main__":
    setup_system()
