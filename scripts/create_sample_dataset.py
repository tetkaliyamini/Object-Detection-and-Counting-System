"""
Helper script to create a sample dataset structure and show you what you need
"""

import os
import shutil
from pathlib import Path

def create_sample_structure():
    """Create the exact folder structure you need"""
    
    # Create directories
    directories = [
        "raw_data/images",
        "raw_data/labels", 
        "sample_videos",
        "output_videos"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created: {directory}")
    
    # Create example files to show format
    create_example_label()
    create_readme_files()

def create_example_label():
    """Create an example YOLO label file"""
    example_label = """0 0.5 0.3 0.2 0.4
1 0.7 0.6 0.15 0.25
2 0.2 0.8 0.3 0.2"""
    
    with open("raw_data/labels/example_image.txt", "w") as f:
        f.write(example_label)
    
    print("✅ Created example label file showing YOLO format")

def create_readme_files():
    """Create README files explaining what goes where"""
    
    images_readme = """# Images Folder
Place your training images here (.jpg, .png, .jpeg)

Example:
- hanger_001.jpg
- hanger_002.jpg  
- person_001.jpg
- vehicle_001.jpg

You need 200-500 images per object class for good results.
"""
    
    labels_readme = """# Labels Folder  
Place your YOLO format annotation files here (.txt)

Each image needs a corresponding .txt file with same name:
- hanger_001.txt (for hanger_001.jpg)
- person_001.txt (for person_001.jpg)

Format: class_id center_x center_y width height
All coordinates normalized 0-1

Example content:
0 0.5 0.3 0.2 0.4  (class 0 at center 0.5,0.3 with size 0.2x0.4)
"""
    
    with open("raw_data/images/README.md", "w") as f:
        f.write(images_readme)
        
    with open("raw_data/labels/README.md", "w") as f:
        f.write(labels_readme)
    
    print("✅ Created README files with instructions")

if __name__ == "__main__":
    print("🏗️ Setting up your project structure...")
    create_sample_structure()
    print("\n🎉 Setup complete! Now follow the steps in quick_start_guide.py")
