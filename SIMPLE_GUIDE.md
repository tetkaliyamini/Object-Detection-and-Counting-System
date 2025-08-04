# SIMPLE VIDEO OBJECT DETECTION

## JUST 3 STEPS:

### 1. Install Requirements
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 2. Add Your Videos
- Put your video files in `input_videos/` folder
- Supported: .mp4, .avi, .mov, .mkv

### 3. Run Detection
\`\`\`bash
python run_detection.py
\`\`\`

## THAT'S IT!

Your processed videos will appear in `output_videos/` folder with:
- ✅ Bounding boxes around detected objects
- ✅ Object labels and confidence scores  
- ✅ Real-time object counting
- ✅ Statistics panel

## FOLDER STRUCTURE:
\`\`\`
project/
├── input_videos/          ← PUT YOUR VIDEOS HERE
├── output_videos/         ← RESULTS APPEAR HERE
├── sample_videos/         ← Test videos
├── run_detection.py       ← RUN THIS FILE
└── simple_video_detector.py
\`\`\`

## DETECTABLE OBJECTS:
- **People & Animals**: person, cat, dog, horse, bird
- **Vehicles**: car, truck, bus, motorcycle, bicycle  
- **Objects**: chair, table, laptop, phone, bottle
- **And 75+ more objects!**

## NO WEBCAM NEEDED - JUST VIDEO FILES!
