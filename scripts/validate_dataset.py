"""
Validate your dataset before training
"""

import os
import cv2
from pathlib import Path

def validate_dataset():
    """Check if your dataset is ready for training"""
    
    print("🔍 VALIDATING YOUR DATASET")
    print("=" * 40)
    
    # Check folder structure
    required_folders = [
        "raw_data/images",
        "raw_data/labels"
    ]
    
    for folder in required_folders:
        if os.path.exists(folder):
            print(f"✅ {folder} exists")
        else:
            print(f"❌ {folder} missing - create this folder!")
            return False
    
    # Count images and labels
    images_path = "raw_data/images"
    labels_path = "raw_data/labels"
    
    image_files = [f for f in os.listdir(images_path) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    label_files = [f for f in os.listdir(labels_path) 
                   if f.endswith('.txt')]
    
    print(f"\n📊 DATASET STATISTICS:")
    print(f"Images found: {len(image_files)}")
    print(f"Label files found: {len(label_files)}")
    
    # Check if each image has corresponding label
    missing_labels = []
    for img_file in image_files:
        label_file = os.path.splitext(img_file)[0] + '.txt'
        if label_file not in label_files:
            missing_labels.append(label_file)
    
    if missing_labels:
        print(f"\n⚠️ WARNING: {len(missing_labels)} images missing labels:")
        for missing in missing_labels[:5]:  # Show first 5
            print(f"   - {missing}")
        if len(missing_labels) > 5:
            print(f"   ... and {len(missing_labels) - 5} more")
    else:
        print("✅ All images have corresponding labels!")
    
    # Validate label format
    print(f"\n🔍 CHECKING LABEL FORMAT:")
    valid_labels = 0
    invalid_labels = []
    
    for label_file in label_files[:10]:  # Check first 10
        label_path = os.path.join(labels_path, label_file)
        try:
            with open(label_path, 'r') as f:
                lines = f.readlines()
                for line in lines:
                    parts = line.strip().split()
                    if len(parts) != 5:
                        raise ValueError("Wrong number of values")
                    # Check if all values are numbers
                    [float(x) for x in parts]
            valid_labels += 1
        except Exception as e:
            invalid_labels.append((label_file, str(e)))
    
    print(f"✅ Valid labels checked: {valid_labels}")
    if invalid_labels:
        print(f"❌ Invalid labels found: {len(invalid_labels)}")
        for invalid, error in invalid_labels:
            print(f"   - {invalid}: {error}")
    
    # Recommendations
    print(f"\n💡 RECOMMENDATIONS:")
    total_images = len(image_files)
    if total_images < 100:
        print(f"⚠️ You have {total_images} images. Recommend 200+ per class for good results")
    elif total_images < 300:
        print(f"✅ You have {total_images} images. Good for initial training!")
    else:
        print(f"🎉 You have {total_images} images. Excellent dataset size!")
    
    # Check if ready for training
    if len(image_files) > 50 and len(missing_labels) == 0 and len(invalid_labels) == 0:
        print(f"\n🚀 DATASET IS READY FOR TRAINING!")
        print(f"Run: python scripts/train_yolo_model.py")
        return True
    else:
        print(f"\n❌ DATASET NEEDS MORE WORK")
        print(f"Fix the issues above before training")
        return False

if __name__ == "__main__":
    validate_dataset()
