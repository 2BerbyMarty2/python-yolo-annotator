"""
YOLO Architect - Image Saver
Handles safe file copying and YOLO label generation
"""

import os
import shutil
from datetime import datetime
from pathlib import Path


class ImageSaver:
    def __init__(self, destination_folder, object_name):
        self.destination_folder = destination_folder
        self.object_name = object_name
        self.counter = 0
        
        # Create subdirectories
        self.images_dir = os.path.join(destination_folder, "images")
        self.labels_dir = os.path.join(destination_folder, "labels")
        
        os.makedirs(self.images_dir, exist_ok=True)
        os.makedirs(self.labels_dir, exist_ok=True)
        
        # Get current date for naming
        self.date_stamp = datetime.now().strftime("%Y%m%d")
        
        # Find next available counter
        self.initialize_counter()
        
    def initialize_counter(self):
        """Find the next available file counter"""
        existing_files = os.listdir(self.images_dir)
        
        max_counter = -1
        prefix = f"{self.object_name}_{self.date_stamp}_"
        
        for filename in existing_files:
            if filename.startswith(prefix):
                try:
                    # Extract counter from filename
                    counter_str = filename[len(prefix):].split('.')[0]
                    counter = int(counter_str)
                    max_counter = max(max_counter, counter)
                except ValueError:
                    continue
                    
        self.counter = max_counter + 1
        
    def generate_filename(self, extension):
        """Generate a unique filename"""
        filename = f"{self.object_name}_{self.date_stamp}_{self.counter}{extension}"
        return filename
        
    def save_image_and_labels(self, source_image_path, annotations):
        """
        Save image copy and corresponding YOLO label file
        
        Args:
            source_image_path: Path to the original image
            annotations: List of YOLO annotations (class_id, x_center, y_center, width, height)
        """
        # Get file extension
        extension = Path(source_image_path).suffix
        
        # Generate new filename
        new_filename = self.generate_filename(extension)
        label_filename = self.generate_filename('.txt')
        
        # Define destination paths
        dest_image_path = os.path.join(self.images_dir, new_filename)
        dest_label_path = os.path.join(self.labels_dir, label_filename)
        
        try:
            # Copy image (never modify original)
            shutil.copy2(source_image_path, dest_image_path)
            
            # Write label file
            with open(dest_label_path, 'w') as f:
                for ann in annotations:
                    # YOLO format: class_id x_center y_center width height
                    line = f"{ann['class_id']} {ann['x_center']:.6f} {ann['y_center']:.6f} {ann['width']:.6f} {ann['height']:.6f}\n"
                    f.write(line)
                    
            # Increment counter for next file
            self.counter += 1
            
            return True, new_filename
            
        except Exception as e:
            print(f"Error saving files: {e}")
            return False, None
            
    def get_statistics(self):
        """Get statistics about saved files"""
        try:
            image_count = len(os.listdir(self.images_dir))
            label_count = len(os.listdir(self.labels_dir))
            
            return {
                'images_saved': image_count,
                'labels_saved': label_count,
                'current_counter': self.counter
            }
        except Exception as e:
            print(f"Error getting statistics: {e}")
            return {
                'images_saved': 0,
                'labels_saved': 0,
                'current_counter': 0
            }