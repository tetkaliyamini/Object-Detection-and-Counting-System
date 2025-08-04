# 🚀 INSTANT RUN GUIDE

## ONE COMMAND TO RUN EVERYTHING:

\`\`\`bash
python one_click_demo.py
\`\`\`

That's it! This will:
✅ Download pre-trained YOLO models
✅ Create sample videos  
✅ Run webcam detection
✅ Process sample videos
✅ Show you everything working!

## WHAT YOU GET:

### 🤖 Pre-trained Models:
- **yolov8n.pt** - Fast, lightweight
- **yolov8s.pt** - Better accuracy

### 🎯 Detectable Objects (80 classes):
- **People & Animals**: person, cat, dog, horse, cow, sheep, bird
- **Vehicles**: car, truck, bus, motorcycle, bicycle, airplane, boat
- **Objects**: chair, table, laptop, phone, book, bottle, cup
- **And 60+ more!

### 📹 Ready-to-Use Videos:
- Sample test videos created automatically
- Real-world video samples downloaded

## MANUAL COMMANDS:

### Webcam Detection:
\`\`\`bash
python enhanced_detection_system.py --model yolov8n.pt --source webcam
\`\`\`

### Video File Processing:
\`\`\`bash
python enhanced_detection_system.py --model yolov8n.pt --source your_video.mp4 --output processed_video.mp4
\`\`\`

### High Accuracy Mode:
\`\`\`bash
python enhanced_detection_system.py --model yolov8s.pt --source webcam --conf 0.6
\`\`\`

## FEATURES:

✅ **Real-time object counting**
✅ **80 different object types**
✅ **FPS monitoring**
✅ **Maximum count tracking**
✅ **Professional UI with statistics**
✅ **Video export capability**
✅ **Webcam and video file support**

## CONTROLS:

- **'q'** - Quit
- **'r'** - Reset counts
- **Mouse** - No interaction needed

## SYSTEM REQUIREMENTS:

- **Python 3.8+**
- **Webcam** (for live detection)
- **4GB RAM** minimum
- **GPU** optional (faster processing)

## TROUBLESHOOTING:

**No webcam detected?**
\`\`\`bash
python enhanced_detection_system.py --model yolov8n.pt --source sample_videos/test_video_1.mp4
\`\`\`

**Want higher accuracy?**
\`\`\`bash
python enhanced_detection_system.py --model yolov8s.pt --source webcam --conf 0.7
\`\`\`

**Processing too slow?**
\`\`\`bash
python enhanced_detection_system.py --model yolov8n.pt --source webcam --conf 0.3
\`\`\`

## 🎉 ENJOY YOUR OBJECT DETECTION SYSTEM!
