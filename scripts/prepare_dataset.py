"""
Dataset Preparation Script
This script helps organize and prepare your dataset for YOLO training
"""

import os
import shutil
import random
from pathlib import Path
import json

def create_directory_structure(base_path):
    """Create the required directory structure for YOLO dataset"""
    directories = [
        'images/train',
        'images/val', 
        'images/test',
        'labels/train',
        'labels/val',
        'labels/test'
    ]
    
    for directory in directories:
        os.makedirs(os.path.join(base_path, directory), exist_ok=True)
    
    print(f"Directory structure created at {base_path}")

def split_dataset(images_path, labels_path, output_path, train_ratio=0.7, val_ratio=0.2):
    """Split dataset into train, validation, and test sets"""
    
    # Get all image files
    image_files = [f for f in os.listdir(images_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    random.shuffle(image_files)
    
    # Calculate split indices
    total_images = len(image_files)
    train_end = int(total_images * train_ratio)
    val_end = int(total_images * (train_ratio + val_ratio))
    
    # Split files
    train_files = image_files[:train_end]
    val_files = image_files[train_end:val_end]
    test_files = image_files[val_end:]
    
    # Copy files to respective directories
    for split_name, file_list in [('train', train_files), ('val', val_files), ('test', test_files)]:
        for filename in file_list:
            # Copy image
            src_img = os.path.join(images_path, filename)
            dst_img = os.path.join(output_path, 'images', split_name, filename)
            shutil.copy2(src_img, dst_img)
            
            # Copy corresponding label file
            label_filename = os.path.splitext(filename)[0] + '.txt'
            src_label = os.path.join(labels_path, label_filename)
            dst_label = os.path.join(output_path, 'labels', split_name, label_filename)
            
            if os.path.exists(src_label):
                shutil.copy2(src_label, dst_label)
    
    print(f"Dataset split completed:")
    print(f"Train: {len(train_files)} images")
    print(f"Validation: {len(val_files)} images") 
    print(f"Test: {len(test_files)} images")

def convert_annotations_to_yolo(annotations_file, class_mapping, output_labels_path):
    """Convert annotation format to YOLO format if needed"""
    # This function would convert from other formats (COCO, Pascal VOC, etc.) to YOLO
    # Implementation depends on your current annotation format
    pass

if __name__ == "__main__":
    # Configuration
    BASE_DATASET_PATH = "dataset"
    RAW_IMAGES_PATH = "raw_data/images"  # Path to your raw images
    RAW_LABELS_PATH = "raw_data/labels"  # Path to your raw labels (YOLO format)
    
    # Create directory structure
    create_directory_structure(BASE_DATASET_PATH)
    
    # Split dataset
    if os.path.exists(RAW_IMAGES_PATH) and os.path.exists(RAW_LABELS_PATH):
        split_dataset(RAW_IMAGES_PATH, RAW_LABELS_PATH, BASE_DATASET_PATH)
    else:
        print("Please ensure raw_data/images and raw_data/labels directories exist")
        print("Place your images and corresponding YOLO format label files there")
