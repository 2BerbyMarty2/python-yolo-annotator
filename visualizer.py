"""
YOLO Architect - Image Visualizer
Handles image display, bounding box drawing, and coordinate management
"""

import tkinter as tk
from PIL import Image, ImageTk


class ImageVisualizer:
    def __init__(self, parent, update_callback):
        self.parent = parent
        self.update_callback = update_callback
        
        # Canvas setup
        self.canvas = tk.Canvas(
            parent, 
            cursor="cross"
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # State
        self.current_image = None
        self.photo_image = None
        self.original_size = (0, 0)
        self.display_size = (0, 0)
        self.scale_factor = 1.0
        self.offset_x = 0
        self.offset_y = 0
        
        # Bounding boxes
        self.boxes = []  # List of {class_id, x1, y1, x2, y2, canvas_rect}
        self.current_box = None
        self.start_x = None
        self.start_y = None
        self.selected_box_index = None
        
        # Classes
        self.classes = []
        self.current_class_index = 0
        
        # Colors
        self.box_color_drawing = "#ff4444"  # Red while drawing
        self.box_color_saved = "#44ff44"    # Green when saved
        self.box_color_selected = "#ffff44" # Yellow when selected
        
        # Bind mouse events
        self.canvas.bind('<Button-1>', self.on_mouse_down)
        self.canvas.bind('<B1-Motion>', self.on_mouse_drag)
        self.canvas.bind('<ButtonRelease-1>', self.on_mouse_up)
        self.canvas.bind('<Configure>', self.on_canvas_resize)
        
    def load_image(self, image_path):
        """Load and display an image"""
        try:
            # Load original image
            self.current_image = Image.open(image_path)
            self.original_size = self.current_image.size
            
            # Clear previous boxes
            self.boxes = []
            self.selected_box_index = None
            
            # Resize and display
            self.resize_and_display()
            
        except Exception as e:
            print(f"Error loading image: {e}")
            
    def resize_and_display(self):
        """Resize image to fit canvas while maintaining aspect ratio"""
        if not self.current_image:
            return
            
        # Get canvas size
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            return
            
        # Calculate scaling factor to fit image in canvas
        img_width, img_height = self.original_size
        
        scale_x = canvas_width / img_width
        scale_y = canvas_height / img_height
        self.scale_factor = min(scale_x, scale_y) * 0.95  # 95% to add padding
        
        # Calculate display size
        display_width = int(img_width * self.scale_factor)
        display_height = int(img_height * self.scale_factor)
        self.display_size = (display_width, display_height)
        
        # Calculate offset to center image
        self.offset_x = (canvas_width - display_width) // 2
        self.offset_y = (canvas_height - display_height) // 2
        
        # Resize image
        resized_image = self.current_image.resize(
            (display_width, display_height), 
            Image.Resampling.LANCZOS
        )
        
        # Convert to PhotoImage
        self.photo_image = ImageTk.PhotoImage(resized_image)
        
        # Display on canvas
        self.canvas.delete("all")
        self.canvas.create_image(
            self.offset_x, 
            self.offset_y, 
            anchor=tk.NW, 
            image=self.photo_image
        )
        
        # Redraw all boxes
        self.redraw_boxes()
        
    def on_canvas_resize(self, event):
        """Handle canvas resize event"""
        if self.current_image:
            self.resize_and_display()
            
    def on_mouse_down(self, event):
        """Handle mouse button press"""
        # Check if click is within image bounds
        if not self.is_within_image(event.x, event.y):
            return
            
        self.start_x = event.x
        self.start_y = event.y
        
        # Deselect any selected box
        self.selected_box_index = None
        self.redraw_boxes()
        
    def on_mouse_drag(self, event):
        """Handle mouse drag"""
        if self.start_x is None or self.start_y is None:
            return
            
        # Constrain to image bounds
        x = max(self.offset_x, min(event.x, self.offset_x + self.display_size[0]))
        y = max(self.offset_y, min(event.y, self.offset_y + self.display_size[1]))
        
        # Delete previous temporary box
        if self.current_box:
            self.canvas.delete(self.current_box)
            
        # Draw new temporary box
        self.current_box = self.canvas.create_rectangle(
            self.start_x, self.start_y, x, y,
            outline=self.box_color_drawing,
            width=2
        )
        
    def on_mouse_up(self, event):
        """Handle mouse button release"""
        if self.start_x is None or self.start_y is None:
            return
            
        # Constrain to image bounds
        end_x = max(self.offset_x, min(event.x, self.offset_x + self.display_size[0]))
        end_y = max(self.offset_y, min(event.y, self.offset_y + self.display_size[1]))
        
        # Calculate box coordinates
        x1 = min(self.start_x, end_x)
        y1 = min(self.start_y, end_y)
        x2 = max(self.start_x, end_x)
        y2 = max(self.start_y, end_y)
        
        # Only save if box has meaningful size
        if abs(x2 - x1) > 5 and abs(y2 - y1) > 5:
            # Delete temporary box
            if self.current_box:
                self.canvas.delete(self.current_box)
                
            # Create permanent box
            rect = self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline=self.box_color_saved,
                width=2
            )
            
            # Save box data
            self.boxes.append({
                'class_id': self.current_class_index,
                'x1': x1,
                'y1': y1,
                'x2': x2,
                'y2': y2,
                'canvas_rect': rect
            })
            
            # Update sidebar
            self.update_callback()
        
        # Reset
        self.start_x = None
        self.start_y = None
        self.current_box = None
        
    def is_within_image(self, x, y):
        """Check if coordinates are within image bounds"""
        return (self.offset_x <= x <= self.offset_x + self.display_size[0] and
                self.offset_y <= y <= self.offset_y + self.display_size[1])
                
    def redraw_boxes(self):
        """Redraw all bounding boxes"""
        for i, box in enumerate(self.boxes):
            # Delete old rectangle
            if box['canvas_rect']:
                self.canvas.delete(box['canvas_rect'])
                
            # Determine color
            if i == self.selected_box_index:
                color = self.box_color_selected
                width = 3
            else:
                color = self.box_color_saved
                width = 2
                
            # Draw new rectangle
            rect = self.canvas.create_rectangle(
                box['x1'], box['y1'], box['x2'], box['y2'],
                outline=color,
                width=width
            )
            box['canvas_rect'] = rect
            
    def select_box(self, index):
        """Select a bounding box"""
        if 0 <= index < len(self.boxes):
            self.selected_box_index = index
            self.redraw_boxes()
            
    def delete_box(self, index):
        """Delete a specific bounding box"""
        if 0 <= index < len(self.boxes):
            box = self.boxes[index]
            self.canvas.delete(box['canvas_rect'])
            del self.boxes[index]
            self.selected_box_index = None
            
    def undo_last_box(self):
        """Delete the most recently added box"""
        if self.boxes:
            box = self.boxes[-1]
            self.canvas.delete(box['canvas_rect'])
            del self.boxes[-1]
            
    def set_classes(self, classes):
        """Set the available classes"""
        self.classes = classes
        
    def set_current_class(self, class_index):
        """Set the current class for new boxes"""
        if 0 <= class_index < len(self.classes):
            self.current_class_index = class_index
            
    def get_yolo_annotations(self):
        """Convert boxes to YOLO format (normalized coordinates)"""
        annotations = []
        
        if not self.original_size[0] or not self.original_size[1]:
            return annotations
            
        img_width, img_height = self.original_size
        
        for box in self.boxes:
            # Convert display coordinates to original image coordinates
            x1_orig = (box['x1'] - self.offset_x) / self.scale_factor
            y1_orig = (box['y1'] - self.offset_y) / self.scale_factor
            x2_orig = (box['x2'] - self.offset_x) / self.scale_factor
            y2_orig = (box['y2'] - self.offset_y) / self.scale_factor
            
            # Calculate center and dimensions (normalized)
            x_center = ((x1_orig + x2_orig) / 2) / img_width
            y_center = ((y1_orig + y2_orig) / 2) / img_height
            width = (x2_orig - x1_orig) / img_width
            height = (y2_orig - y1_orig) / img_height
            
            # Clamp values to [0, 1]
            x_center = max(0.0, min(1.0, x_center))
            y_center = max(0.0, min(1.0, y_center))
            width = max(0.0, min(1.0, width))
            height = max(0.0, min(1.0, height))
            
            annotations.append({
                'class_id': box['class_id'],
                'x_center': x_center,
                'y_center': y_center,
                'width': width,
                'height': height
            })
            
        return annotations