#  Object Detection and Counting System

A comprehensive Python-based object detection system that automatically detects and counts objects in video feeds using YOLO (You Only Look Once) deep learning model. The system processes videos automatically, displays bounding boxes around detected objects, and provides real-time object counting with professional statistics.

## 🌟 Features

- ✅ **Automatic Video Processing** - Videos stop and save automatically when finished
- ✅ **Real-time Object Detection** - Detects 80+ different object types
- ✅ **Object Counting** - Counts objects per frame and tracks maximum counts
- ✅ **Batch Processing** - Process multiple videos automatically
- ✅ **Professional UI** - Clean interface with statistics panel
- ✅ **Progress Tracking** - Shows completion percentage and ETA
- ✅ **Multiple Formats** - Supports MP4, AVI, MOV, MKV formats
- ✅ **No Manual Intervention** - Fully automated processing
- ✅ **Export Capabilities** - Saves processed videos with annotations

## 🎯 Detectable Objects (80 Classes)

### People & Animals
- person, cat, dog, horse, cow, sheep, bird, bear, zebra, giraffe, elephant

### Vehicles  
- car, truck, bus, motorcycle, bicycle, airplane, boat, train

### Objects
- chair, table, laptop, phone, bottle, book, cup, bowl, clock, tv

### Sports & Recreation
- sports ball, frisbee, skateboard, surfboard, tennis racket, baseball bat

### Food Items
- banana, apple, sandwich, pizza, donut, cake, orange, broccoli

### Household Items
- microwave, oven, toaster, refrigerator, sink, bed, couch, toilet

**And 40+ more object types!**

## 🛠️ Technologies Used

### Core Technologies
- **Python 3.8+** - Main programming language
- **OpenCV (cv2)** - Computer vision and video processing
- **Ultralytics YOLO** - State-of-the-art object detection model
- **PyTorch** - Deep learning framework (backend for YOLO)
- **NumPy** - Numerical computing and array operations

### Machine Learning
- **YOLOv8** - Latest version of YOLO object detection
- **Pre-trained COCO Dataset** - 80 object classes
- **Real-time Inference** - Optimized for speed and accuracy
- **Non-Maximum Suppression** - Removes duplicate detections

### Video Processing
- **FFmpeg (via OpenCV)** - Video encoding/decoding
- **MP4V Codec** - Video compression
- **Frame-by-frame Processing** - Real-time analysis
- **Multi-format Support** - MP4, AVI, MOV, MKV

### User Interface
- **OpenCV GUI** - Real-time video display
- **Custom Graphics** - Bounding boxes and labels
- **Statistics Panel** - Object counts and performance metrics
- **Progress Tracking** - Completion percentage and ETA

## 📋 Prerequisites

### System Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux Ubuntu 18.04+
- **Python**: Version 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: 2GB free space for models and videos
- **GPU**: Optional (NVIDIA GPU with CUDA for faster processing)

### Hardware Recommendations
- **CPU**: Intel i5 or AMD Ryzen 5 (or better)
- **GPU**: NVIDIA GTX 1060 or better (optional but recommended)
- **RAM**: 8GB or more for large videos
- **Storage**: SSD recommended for faster video processing

## 🚀 Setup Instructions

### Step 1: Clone or Download the Project
\`\`\`bash
# Option 1: Clone from repository
git clone <repository-url>
cd object-detection-system

# Option 2: Download and extract ZIP file
# Extract to your desired folder
\`\`\`

### Step 2: Install Python Dependencies
\`\`\`bash
# Install required packages
pip install -r requirements.txt

# Or install individually:
pip install ultralytics>=8.0.0
pip install opencv-python>=4.8.0
pip install numpy>=1.21.0
pip install torch>=2.0.0
pip install torchvision>=0.15.0
\`\`\`

### Step 3: Verify Installation
\`\`\`bash
# Test if everything is installed correctly
python -c "import cv2, ultralytics, torch, numpy; print('All dependencies installed successfully!')"
\`\`\`

### Step 4: Create Project Structure
\`\`\`bash
# The script will create these folders automatically, but you can create them manually:
mkdir input_videos
mkdir output_videos
\`\`\`

I'll fix the Unicode error and create a simplified version that works with video files only (no webcam). You can upload your videos and it will detect objects!

```typescriptreact project="yolo-object-detection-system"
...
```



Now you can simply:

### 1. Install Requirements:

```shellscript
pip install -r requirements.txt
```

### 2. Add Your Videos:

- Create `input_videos/` folder
- Put your video files there (.mp4, .avi, .mov, .mkv)


### 3. Run Detection:

```shellscript
python run_detection.py
```
\`\`\`

## 📁 Project Structure

\`\`\`
object-detection-system/
├── 📁 input_videos/              # PUT YOUR VIDEOS HERE
│   ├── video1.mp4
│   ├── video2.avi
│   └── video3.mov
├── 📁 output_videos/             # PROCESSED VIDEOS APPEAR HERE
│   ├── detected_video1.mp4
│   ├── detected_video2.mp4
│   └── detected_video3.mp4
├── 📄 auto_video_processor.py    # Main processing script
├── 📄 quick_start.py             # One-click starter
├── 📄 batch_processor.py         # Batch processing
├── 📄 silent_processor.py        # Silent processing
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # This file
└── 📄 AUTO_PROCESSING_GUIDE.md   # Detailed usage guide
\`\`\`

## 🎮 Usage Instructions

### Step 1: Add Your Videos
1. Copy your video files to the `input_videos/` folder
2. Supported formats: `.mp4`, `.avi`, `.mov`, `.mkv`
3. Any resolution and frame rate supported

### Step 2: Run Processing
\`\`\`bash
python quick_start.py
\`\`\`

### Step 3: Monitor Progress
- Watch the console for progress updates
- Each video shows completion percentage and ETA
- Preview window displays real-time detection (optional)

### Step 4: Get Results
- Processed videos appear in `output_videos/` folder
- Each video has bounding boxes and object labels
- File naming: `input.mp4` → `detected_input.mp4`

## ⚙️ Configuration Options

### Confidence Threshold
```python
# Adjust detection sensitivity (0.0 to 1.0)
processor = AutoVideoProcessor("yolov8n.pt", confidence_threshold=0.5)

# Lower = more detections (may include false positives)
# Higher = fewer detections (more accurate)
