"""
Download pre-trained YOLO models for quick start
"""

from ultralytics import YOLO
import os

def download_yolo_models():
    """Download different YOLO model variants"""
    models = ['yolov8n.pt', 'yolov8s.pt', 'yolov8m.pt']
    
    print("Downloading pre-trained YOLO models...")
    
    for model_name in models:
        print(f"Downloading {model_name}...")
        model = YOLO(model_name)
        print(f"✓ {model_name} downloaded successfully")
    
    print("All models downloaded!")

if __name__ == "__main__":
    download_yolo_models()
