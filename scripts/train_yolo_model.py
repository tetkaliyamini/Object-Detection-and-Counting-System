"""
YOLO Model Training Script
This script handles the complete training pipeline for custom object detection
"""

import os
import yaml
from ultralytics import YOLO
import torch

def setup_training_environment():
    """Setup the training environment and check GPU availability"""
    print("Setting up training environment...")
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
    
def create_dataset_yaml(dataset_path, class_names):
    """Create dataset configuration file for YOLO training"""
    dataset_config = {
        'path': dataset_path,
        'train': 'images/train',
        'val': 'images/val',
        'test': 'images/test',
        'nc': len(class_names),
        'names': class_names
    }
    
    with open(f'{dataset_path}/dataset.yaml', 'w') as f:
        yaml.dump(dataset_config, f)
    
    print(f"Dataset configuration saved to {dataset_path}/dataset.yaml")
    return f'{dataset_path}/dataset.yaml'

def train_yolo_model(dataset_yaml_path, model_size='yolov8n', epochs=100, img_size=640):
    """Train YOLO model with custom dataset"""
    print(f"Starting training with {model_size} model...")
    
    # Load pre-trained YOLO model
    model = YOLO(f'{model_size}.pt')
    
    # Train the model
    results = model.train(
        data=dataset_yaml_path,
        epochs=epochs,
        imgsz=img_size,
        batch=16,
        device='0' if torch.cuda.is_available() else 'cpu',
        project='runs/detect',
        name='custom_yolo_training',
        save=True,
        save_period=10,
        val=True,
        plots=True,
        verbose=True
    )
    
    print("Training completed!")
    return model, results

def validate_model(model, dataset_yaml_path):
    """Validate the trained model"""
    print("Validating model...")
    results = model.val(data=dataset_yaml_path)
    print(f"Validation mAP50: {results.box.map50}")
    print(f"Validation mAP50-95: {results.box.map}")
    return results

if __name__ == "__main__":
    # Configuration
    DATASET_PATH = "dataset"  # Path to your dataset
    CLASS_NAMES = ['hanger', 'person', 'vehicle']  # Customize based on your objects
    MODEL_SIZE = 'yolov8n'  # Options: yolov8n, yolov8s, yolov8m, yolov8l, yolov8x
    EPOCHS = 100
    IMG_SIZE = 640
    
    # Setup environment
    setup_training_environment()
    
    # Create dataset configuration
    dataset_yaml = create_dataset_yaml(DATASET_PATH, CLASS_NAMES)
    
    # Train model
    model, training_results = train_yolo_model(
        dataset_yaml, MODEL_SIZE, EPOCHS, IMG_SIZE
    )
    
    # Validate model
    validation_results = validate_model(model, dataset_yaml)
    
    print("Training pipeline completed successfully!")
    print(f"Best model saved at: runs/detect/custom_yolo_training/weights/best.pt")
