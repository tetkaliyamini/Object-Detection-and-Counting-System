"""
Quick Start Guide - Step by step instructions for your project
"""

def print_step_by_step_guide():
    print("🎯 OBJECT DETECTION PROJECT - STEP BY STEP GUIDE")
    print("=" * 60)
    
    print("\n📋 PHASE 1: SETUP (15 minutes)")
    print("1. Install Python 3.8+ and create virtual environment")
    print("2. pip install -r requirements.txt")
    print("3. python scripts/download_pretrained_model.py")
    
    print("\n📸 PHASE 2: DATA COLLECTION (2-5 days)")
    print("4. Collect 200-500 images per object class")
    print("   - Hangers: Take photos from different angles, lighting")
    print("   - People: Various poses, clothing, backgrounds") 
    print("   - Vehicles: Different types, angles, distances")
    print("5. Organize images in raw_data/images/ folder")
    
    print("\n🏷️ PHASE 3: ANNOTATION (1-3 days)")
    print("6. Download LabelImg: pip install labelImg")
    print("7. Run: labelImg")
    print("8. Draw bounding boxes around objects")
    print("9. Save annotations in YOLO format")
    print("10. Place .txt files in raw_data/labels/")
    
    print("\n🔧 PHASE 4: DATASET PREPARATION (30 minutes)")
    print("11. python scripts/prepare_dataset.py")
    print("12. Verify dataset structure is created correctly")
    
    print("\n🚀 PHASE 5: MODEL TRAINING (4-12 hours)")
    print("13. Edit CLASS_NAMES in train_yolo_model.py")
    print("14. python scripts/train_yolo_model.py")
    print("15. Wait for training to complete")
    print("16. Best model saved in runs/detect/custom_yolo_training/weights/best.pt")
    
    print("\n🎬 PHASE 6: TESTING & DEPLOYMENT")
    print("17. Test webcam: python object_detection_system.py --model best.pt --source webcam")
    print("18. Test video: python object_detection_system.py --model best.pt --source video.mp4")
    
    print("\n" + "=" * 60)
    print("💡 TIPS:")
    print("- Start with 100 images per class for quick testing")
    print("- Use good lighting when taking photos")
    print("- Include variety in backgrounds and angles")
    print("- Training time depends on your GPU (faster) or CPU (slower)")

if __name__ == "__main__":
    print_step_by_step_guide()
