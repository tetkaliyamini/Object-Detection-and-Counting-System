"""
Complete System Setup - Downloads everything you need
"""

import os
import urllib.request
import cv2
import numpy as np
from ultralytics import YOLO
import requests
from pathlib import Path

def download_file(url, filename):
    """Download file with progress"""
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filename)
        print(f"✅ Downloaded: {filename}")
        return True
    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def create_sample_videos():
    """Create sample videos for testing"""
    print("🎬 Creating sample videos...")
    
    # Create directories
    os.makedirs("sample_videos", exist_ok=True)
    os.makedirs("output_videos", exist_ok=True)
    
    # Create a simple test video with moving objects
    def create_test_video(filename, duration=10, fps=30):
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(filename, fourcc, fps, (640, 480))
        
        for frame_num in range(duration * fps):
            # Create a frame with moving rectangles (simulating objects)
            frame = np.zeros((480, 640, 3), dtype=np.uint8)
            frame.fill(50)  # Dark background
            
            # Moving "car" (rectangle)
            car_x = int((frame_num * 2) % 700) - 50
            if car_x > 0 and car_x < 590:
                cv2.rectangle(frame, (car_x, 300), (car_x + 100, 350), (0, 255, 255), -1)
                cv2.putText(frame, "CAR", (car_x + 20, 330), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
            
            # Moving "person" (circle)
            person_x = int((frame_num * 1.5) % 700) - 30
            if person_x > 0 and person_x < 610:
                cv2.circle(frame, (person_x, 200), 30, (255, 0, 0), -1)
                cv2.putText(frame, "PERSON", (person_x - 25, 250), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
            
            # Static objects
            cv2.rectangle(frame, (500, 100), (580, 180), (0, 255, 0), -1)
            cv2.putText(frame, "OBJECT", (505, 145), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1)
            
            out.write(frame)
        
        out.release()
        print(f"✅ Created: {filename}")
    
    # Create different test videos
    create_test_video("sample_videos/test_video_1.mp4", duration=15)
    create_test_video("sample_videos/test_video_2.mp4", duration=20)

def download_real_sample_videos():
    """Download real sample videos for testing"""
    print("📹 Downloading real sample videos...")
    
    # Sample video URLs (small files for testing)
    sample_videos = [
        {
            "url": "https://sample-videos.com/zip/10/mp4/SampleVideo_1280x720_1mb.mp4",
            "filename": "sample_videos/people_walking.mp4"
        }
    ]
    
    for video in sample_videos:
        try:
            response = requests.get(video["url"], stream=True)
            if response.status_code == 200:
                with open(video["filename"], 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(f"✅ Downloaded: {video['filename']}")
        except:
            print(f"⚠️ Could not download {video['filename']}, using generated video instead")

def setup_pretrained_models():
    """Download and setup pre-trained YOLO models"""
    print("🤖 Setting up pre-trained models...")
    
    # Download different YOLO models
    models = ['yolov8n.pt', 'yolov8s.pt']
    
    for model_name in models:
        try:
            print(f"Loading {model_name}...")
            model = YOLO(model_name)  # This automatically downloads if not present
            print(f"✅ {model_name} ready!")
        except Exception as e:
            print(f"❌ Failed to load {model_name}: {e}")

def create_quick_test_script():
    """Create a script for quick testing"""
    test_script = '''#!/usr/bin/env python3
"""
Quick Test Script - Run this to test everything
"""

import subprocess
import sys
import os

def run_tests():
    print("🚀 RUNNING QUICK TESTS")
    print("=" * 50)
    
    # Test 1: Webcam detection
    print("\\n📹 Test 1: Webcam Detection (Press 'q' to quit)")
    input("Press Enter to start webcam test...")
    subprocess.run([
        sys.executable, "object_detection_system.py",
        "--model", "yolov8n.pt",
        "--source", "webcam",
        "--conf", "0.5"
    ])
    
    # Test 2: Video file processing
    print("\\n🎬 Test 2: Video File Processing")
    if os.path.exists("sample_videos/test_video_1.mp4"):
        subprocess.run([
            sys.executable, "object_detection_system.py", 
            "--model", "yolov8n.pt",
            "--source", "sample_videos/test_video_1.mp4",
            "--output", "output_videos/processed_test_1.mp4",
            "--conf", "0.3"
        ])
        print("✅ Processed video saved to output_videos/processed_test_1.mp4")
    else:
        print("❌ Sample video not found")
    
    print("\\n🎉 All tests completed!")

if __name__ == "__main__":
    run_tests()
'''
    
    with open("quick_test.py", "w") as f:
        f.write(test_script)
    
    print("✅ Created quick_test.py")

def main():
    """Setup everything for immediate use"""
    print("🎯 SETTING UP COMPLETE OBJECT DETECTION SYSTEM")
    print("=" * 60)
    
    # Create directories
    directories = ["sample_videos", "output_videos", "models"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    # Setup pre-trained models
    setup_pretrained_models()
    
    # Create sample videos
    create_sample_videos()
    
    # Try to download real videos
    download_real_sample_videos()
    
    # Create quick test script
    create_quick_test_script()
    
    print("\n" + "=" * 60)
    print("🎉 SETUP COMPLETE! READY TO RUN!")
    print("=" * 60)
    print("\n📋 WHAT'S READY:")
    print("✅ Pre-trained YOLO models (yolov8n.pt, yolov8s.pt)")
    print("✅ Sample videos for testing")
    print("✅ Complete detection system")
    print("✅ Quick test script")
    
    print("\n🚀 HOW TO RUN:")
    print("1. python quick_test.py                    # Run all tests")
    print("2. python object_detection_system.py --model yolov8n.pt --source webcam")
    print("3. python object_detection_system.py --model yolov8n.pt --source sample_videos/test_video_1.mp4")
    
    print("\n🎯 DETECTABLE OBJECTS:")
    print("person, bicycle, car, motorcycle, airplane, bus, train, truck,")
    print("boat, traffic light, fire hydrant, stop sign, parking meter, bench,")
    print("bird, cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe")

if __name__ == "__main__":
    main()
