"""
ONE CLICK DEMO - Just run this file!
"""

import subprocess
import sys
import os
import time

def run_demo():
    print("🚀 ONE CLICK OBJECT DETECTION DEMO")
    print("=" * 50)
    
    # Step 1: Setup everything
    print("📦 Step 1: Setting up system...")
    subprocess.run([sys.executable, "setup_complete_system.py"])
    
    print("\n⏳ Waiting 3 seconds...")
    time.sleep(3)
    
    # Step 2: Run webcam demo
    print("\n📹 Step 2: Starting WEBCAM DEMO")
    print("You'll see object detection on your webcam!")
    print("Press 'q' in the video window to quit")
    input("\nPress Enter to start webcam demo...")
    
    subprocess.run([
        sys.executable, "enhanced_detection_system.py",
        "--model", "yolov8n.pt",
        "--source", "webcam",
        "--conf", "0.4"
    ])
    
    # Step 3: Process sample video
    print("\n🎬 Step 3: Processing SAMPLE VIDEO")
    if os.path.exists("sample_videos/test_video_1.mp4"):
        subprocess.run([
            sys.executable, "enhanced_detection_system.py",
            "--model", "yolov8n.pt", 
            "--source", "sample_videos/test_video_1.mp4",
            "--output", "output_videos/demo_output.mp4",
            "--conf", "0.3"
        ])
        print("✅ Demo video processed! Check output_videos/demo_output.mp4")
    
    print("\n🎉 DEMO COMPLETED!")
    print("🎯 You can now detect: people, cars, trucks, bicycles, and 76 other objects!")

if __name__ == "__main__":
    run_demo()
