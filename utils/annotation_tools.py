"""
Utility functions for dataset annotation and preparation
"""

import cv2
import json
import os
from pathlib import Path

def create_annotation_template():
    """Create a template for manual annotation"""
    template = {
        "images": [],
        "annotations": [],
        "categories": [
            {"id": 0, "name": "hanger"},
            {"id": 1, "name": "person"}, 
            {"id": 2, "name": "vehicle"}
        ]
    }
    return template

def convert_coco_to_yolo(coco_annotation_file, output_dir, img_width, img_height):
    """Convert COCO format annotations to YOLO format"""
    with open(coco_annotation_file, 'r') as f:
        coco_data = json.load(f)
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Group annotations by image
    image_annotations = {}
    for ann in coco_data['annotations']:
        image_id = ann['image_id']
        if image_id not in image_annotations:
            image_annotations[image_id] = []
        image_annotations[image_id].append(ann)
    
    # Convert each image's annotations
    for image_info in coco_data['images']:
        image_id = image_info['id']
        image_name = image_info['file_name']
        
        # Create YOLO format file
        yolo_filename = os.path.splitext(image_name)[0] + '.txt'
        yolo_path = os.path.join(output_dir, yolo_filename)
        
        with open(yolo_path, 'w') as f:
            if image_id in image_annotations:
                for ann in image_annotations[image_id]:
                    # Convert COCO bbox to YOLO format
                    x, y, w, h = ann['bbox']
                    
                    # Convert to center coordinates and normalize
                    center_x = (x + w/2) / img_width
                    center_y = (y + h/2) / img_height
                    norm_w = w / img_width
                    norm_h = h / img_height
                    
                    class_id = ann['category_id']
                    
                    f.write(f"{class_id} {center_x:.6f} {center_y:.6f} {norm_w:.6f} {norm_h:.6f}\n")

def visualize_annotations(image_path, label_path, class_names):
    """Visualize YOLO format annotations on images"""
    image = cv2.imread(image_path)
    height, width = image.shape[:2]
    
    if os.path.exists(label_path):
        with open(label_path, 'r') as f:
            lines = f.readlines()
        
        for line in lines:
            parts = line.strip().split()
            if len(parts) == 5:
                class_id, center_x, center_y, w, h = map(float, parts)
                
                # Convert back to pixel coordinates
                x1 = int((center_x - w/2) * width)
                y1 = int((center_y - h/2) * height)
                x2 = int((center_x + w/2) * width)
                y2 = int((center_y + h/2) * height)
                
                # Draw bounding box
                cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                # Draw label
                label = class_names[int(class_id)]
                cv2.putText(image, label, (x1, y1-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    return image
