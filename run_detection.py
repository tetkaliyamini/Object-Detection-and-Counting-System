"""
Simple runner script - just run this!
"""

import os
import subprocess
import sys

def main():
    print("VIDEO OBJECT DETECTION SYSTEM")
    print("=" * 40)
    
    # Step 1: Setup if needed
    if not os.path.exists("input_videos"):
        print("Setting up system...")
        subprocess.run([sys.executable, "setup_simple_system.py"])
        print()
    
    # Step 2: Check for videos
    input_dir = "input_videos"
    video_files = [f for f in os.listdir(input_dir) 
                   if f.lower().endswith(('.mp4', '.avi', '.mov', '.mkv'))]
    
    if not video_files:
        print("NO VIDEOS FOUND!")
        print(f"Please add video files to {input_dir}/ folder")
        print("Then run this script again")
        
        # Copy sample video if available
        if os.path.exists("sample_videos/test_video.mp4"):
            import shutil
            shutil.copy("sample_videos/test_video.mp4", "input_videos/sample_test.mp4")
            print("\nCopied sample video to input_videos/sample_test.mp4")
            print("Run this script again to process it!")
        return
    
    # Step 3: Run detection
    print(f"Found {len(video_files)} video(s) to process")
    subprocess.run([sys.executable, "simple_video_detector.py"])

if __name__ == "__main__":
    main()
