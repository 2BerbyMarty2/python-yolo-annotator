"""
YOLO Architect (Safe Mode) - Main Application
Main controller for the image annotation tool
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import os
from pathlib import Path
from visualizer import ImageVisualizer
from saver import ImageSaver
from yolo_config import YOLOConfigDialog


class ProjectSetupDialog:
    def __init__(self, parent):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Start New Project")
        self.dialog.geometry("500x450")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center the dialog
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (250)
        y = (self.dialog.winfo_screenheight() // 2) - (225)
        self.dialog.geometry(f"500x450+{x}+{y}")
        
        # Result variables
        self.source_folder = None
        self.destination_folder = None
        self.object_name = None
        self.classes = []
        self.success = False
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        # Title
        title_label = tk.Label(
            self.dialog,
            text="YOLO Architect - New Project",
            font=("Arial", 14, "bold")
        )
        title_label.pack(pady=20)
        
        # Source folder section
        source_frame = tk.Frame(self.dialog)
        source_frame.pack(fill=tk.X, padx=30, pady=10)
        
        tk.Label(
            source_frame,
            text="Source Folder (images):",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 5))
        
        source_button_frame = tk.Frame(source_frame)
        source_button_frame.pack(fill=tk.X)
        
        self.source_label = tk.Label(
            source_button_frame,
            text="Not selected",
            relief=tk.SUNKEN,
            anchor="w"
        )
        self.source_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        tk.Button(
            source_button_frame,
            text="Browse",
            command=self.select_source
        ).pack(side=tk.RIGHT)
        
        # Destination folder section
        dest_frame = tk.Frame(self.dialog)
        dest_frame.pack(fill=tk.X, padx=30, pady=10)
        
        tk.Label(
            dest_frame,
            text="Destination Folder (output):",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 5))
        
        dest_button_frame = tk.Frame(dest_frame)
        dest_button_frame.pack(fill=tk.X)
        
        self.dest_label = tk.Label(
            dest_button_frame,
            text="Not selected",
            relief=tk.SUNKEN,
            anchor="w"
        )
        self.dest_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        tk.Button(
            dest_button_frame,
            text="Browse",
            command=self.select_destination
        ).pack(side=tk.RIGHT)
        
        # Object name section
        name_frame = tk.Frame(self.dialog)
        name_frame.pack(fill=tk.X, padx=30, pady=10)
        
        tk.Label(
            name_frame,
            text="Object Name (for file naming):",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 5))
        
        self.name_entry = tk.Entry(name_frame, font=("Arial", 10))
        self.name_entry.pack(fill=tk.X)
        self.name_entry.insert(0, "object")
        
        # Classes section
        classes_frame = tk.Frame(self.dialog)
        classes_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        tk.Label(
            classes_frame,
            text="Classes (one per line):",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 5))
        
        text_frame = tk.Frame(classes_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.classes_text = tk.Text(
            text_frame,
            font=("Arial", 10),
            yscrollcommand=scrollbar.set,
            height=6
        )
        self.classes_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.classes_text.yview)
        
        self.classes_text.insert("1.0", "cat\ndog\nperson")
        
        # Buttons
        button_frame = tk.Frame(self.dialog)
        button_frame.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=self.cancel,
            width=15
        ).pack(side=tk.RIGHT, padx=5)
        
        tk.Button(
            button_frame,
            text="Start Project",
            command=self.start_project,
            width=15
        ).pack(side=tk.RIGHT, padx=5)
        
    def select_source(self):
        """Select source folder"""
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_folder = folder
            self.source_label.config(text=os.path.basename(folder))
            
    def select_destination(self):
        """Select destination folder"""
        folder = filedialog.askdirectory(title="Select Destination Folder")
        if folder:
            self.destination_folder = folder
            self.dest_label.config(text=os.path.basename(folder))
            
    def start_project(self):
        """Validate and start project"""
        # Validate source folder
        if not self.source_folder:
            messagebox.showwarning("Warning", "Please select a source folder")
            return
            
        # Validate destination folder
        if not self.destination_folder:
            messagebox.showwarning("Warning", "Please select a destination folder")
            return
            
        # Validate object name
        object_name = self.name_entry.get().strip()
        if not object_name:
            messagebox.showwarning("Warning", "Please enter an object name")
            return
            
        if not object_name.replace('_', '').replace('-', '').isalnum():
            messagebox.showwarning("Warning", "Object name should only contain letters, numbers, hyphens, and underscores")
            return
            
        # Validate classes
        classes_text = self.classes_text.get("1.0", tk.END).strip()
        if not classes_text:
            messagebox.showwarning("Warning", "Please enter at least one class")
            return
            
        classes = []
        for line in classes_text.split('\n'):
            class_name = line.strip()
            if class_name:
                classes.append(class_name)
                
        if not classes:
            messagebox.showwarning("Warning", "Please enter at least one valid class")
            return
            
        # Save results
        self.object_name = object_name
        self.classes = classes
        self.success = True
        
        # Close dialog
        self.dialog.destroy()
        
    def cancel(self):
        """Cancel the dialog"""
        self.success = False
        self.dialog.destroy()


class YOLOArchitect:
    def __init__(self, root):
        self.root = root
        self.root.title("YOLO Architect (Safe Mode)")
        self.root.geometry("1400x900")
        
        # Application state
        self.source_folder = None
        self.destination_folder = None
        self.image_files = []
        self.current_index = 0
        self.classes = []
        self.current_class_index = 0
        self.object_name = ""
        
        # Components
        self.visualizer = None
        self.saver = None
        
        # Show project setup dialog first
        self.show_project_setup()
        
    def show_project_setup(self):
        """Show project setup dialog on startup"""
        dialog = ProjectSetupDialog(self.root)
        self.root.wait_window(dialog.dialog)
        
        if dialog.success:
            self.source_folder = dialog.source_folder
            self.destination_folder = dialog.destination_folder
            self.object_name = dialog.object_name
            self.classes = dialog.classes
            self.current_class_index = 0
            
            # Load images
            self.load_images()
            
            # Create data.yaml
            self.create_data_yaml()
            
            # Setup UI
            self.setup_ui()
            
            # Start annotation
            if self.image_files:
                self.load_current_image()
                messagebox.showinfo("Ready", f"Project started!\nFound {len(self.image_files)} images\nConfigured {len(self.classes)} classes")
            else:
                messagebox.showwarning("Warning", "No images found in source folder")
        else:
            # User cancelled, exit
            self.root.destroy()
        
    def setup_ui(self):
        """Initialize the user interface"""
        # Top control panel
        control_frame = tk.Frame(self.root, relief=tk.RAISED, borderwidth=1)
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # Buttons
        tk.Button(
            control_frame, 
            text="Save & Next (Enter)", 
            command=self.save_and_next
        ).pack(side=tk.LEFT, padx=5, pady=5)
        
        tk.Button(
            control_frame, 
            text="Done", 
            command=self.finish
        ).pack(side=tk.RIGHT, padx=5, pady=5)
        
        # Main content area
        content_frame = tk.Frame(self.root)
        content_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Sidebar
        self.sidebar = tk.Frame(content_frame, relief=tk.SUNKEN, borderwidth=2, width=300)
        self.sidebar.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 0))
        self.sidebar.pack_propagate(False)
        
        # Sidebar title
        tk.Label(
            self.sidebar, 
            text="Dashboard", 
            font=("Arial", 14, "bold")
        ).pack(pady=10)
        
        # Info labels
        self.info_frame = tk.Frame(self.sidebar)
        self.info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.filename_label = tk.Label(
            self.info_frame, 
            text="File: None", 
            font=("Arial", 9),
            anchor="w",
            wraplength=280
        )
        self.filename_label.pack(fill=tk.X, pady=2)
        
        self.resolution_label = tk.Label(
            self.info_frame, 
            text="Resolution: N/A", 
            font=("Arial", 9),
            anchor="w"
        )
        self.resolution_label.pack(fill=tk.X, pady=2)
        
        self.class_label = tk.Label(
            self.info_frame, 
            text="Class: None", 
            font=("Arial", 10, "bold"),
            anchor="w"
        )
        self.class_label.pack(fill=tk.X, pady=5)
        
        # Progress
        self.progress_label = tk.Label(
            self.info_frame, 
            text="Progress: 0/0", 
            font=("Arial", 9),
            anchor="w"
        )
        self.progress_label.pack(fill=tk.X, pady=2)
        
        # Progress bar
        self.progress_canvas = tk.Canvas(
            self.info_frame, 
            height=20, 
            highlightthickness=1
        )
        self.progress_canvas.pack(fill=tk.X, pady=5)
        
        # Bounding boxes list
        tk.Label(
            self.sidebar, 
            text="Bounding Boxes", 
            font=("Arial", 11, "bold")
        ).pack(pady=(10, 5))
        
        self.boxes_listbox = tk.Listbox(
            self.sidebar, 
            font=("Courier", 9),
            selectmode=tk.SINGLE
        )
        self.boxes_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.boxes_listbox.bind('<<ListboxSelect>>', self.on_box_select)
        
        # Canvas area
        canvas_frame = tk.Frame(content_frame, relief=tk.SUNKEN, borderwidth=2)
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Initialize visualizer
        self.visualizer = ImageVisualizer(canvas_frame, self.update_sidebar)
        self.visualizer.set_classes(self.classes)
        
        # Keyboard shortcuts
        self.root.bind('<Return>', lambda e: self.save_and_next())
        self.root.bind('<space>', lambda e: self.save_and_next())
        self.root.bind('<Delete>', lambda e: self.delete_selected_box())
        self.root.bind('<BackSpace>', lambda e: self.delete_selected_box())
        self.root.bind('<Tab>', lambda e: self.cycle_class())
        
    def load_images(self):
        """Load all image files from source folder"""
        if not self.source_folder:
            return
            
        valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
        self.image_files = []
        
        for file in os.listdir(self.source_folder):
            if Path(file).suffix.lower() in valid_extensions:
                self.image_files.append(file)
        
        self.image_files.sort()
        self.current_index = 0
            
    def load_current_image(self):
        """Load the current image into the visualizer"""
        if not self.image_files or self.current_index >= len(self.image_files):
            return
            
        image_path = os.path.join(self.source_folder, self.image_files[self.current_index])
        self.visualizer.load_image(image_path)
        self.update_sidebar()
        
    def create_data_yaml(self):
        """Create the data.yaml configuration file"""
        if not self.destination_folder or not self.classes:
            return
            
        yaml_path = os.path.join(self.destination_folder, "data.yaml")
        
        with open(yaml_path, 'w') as f:
            f.write(f"# YOLO Dataset Configuration\n")
            f.write(f"# Generated by YOLO Architect (Safe Mode)\n\n")
            f.write(f"train: ./images\n")
            f.write(f"val: ./images\n\n")
            f.write(f"nc: {len(self.classes)}\n")
            f.write(f"names: {self.classes}\n")
            
    def save_and_next(self):
        """Save current annotations and load next image"""
        if not self.image_files:
            messagebox.showwarning("Warning", "No images loaded")
            return
            
        # Initialize saver if needed
        if not self.saver:
            self.saver = ImageSaver(self.destination_folder, self.object_name)
            
        # Get current image info
        current_file = self.image_files[self.current_index]
        source_path = os.path.join(self.source_folder, current_file)
        
        # Get annotations from visualizer
        boxes = self.visualizer.get_yolo_annotations()
        
        # Save image and labels
        self.saver.save_image_and_labels(source_path, boxes)
        
        # Move to next image
        self.current_index += 1
        
        if self.current_index < len(self.image_files):
            self.load_current_image()
        else:
            messagebox.showinfo("Complete", "All images have been annotated!")
            self.finish()
            
    def delete_selected_box(self):
        """Delete the selected bounding box"""
        selection = self.boxes_listbox.curselection()
        if selection:
            index = selection[0]
            self.visualizer.delete_box(index)
        else:
            # If no selection, delete last box
            self.visualizer.undo_last_box()
        self.update_sidebar()
        
    def cycle_class(self):
        """Cycle through available classes"""
        if not self.classes:
            return
            
        self.current_class_index = (self.current_class_index + 1) % len(self.classes)
        self.visualizer.set_current_class(self.current_class_index)
        self.update_sidebar()
        return "break"  # Prevent default Tab behavior
        
    def update_sidebar(self):
        """Update sidebar information"""
        # Update filename
        if self.image_files and self.current_index < len(self.image_files):
            filename = self.image_files[self.current_index]
            self.filename_label.config(text=f"File: {filename}")
        else:
            self.filename_label.config(text="File: None")
            
        # Update resolution
        if self.visualizer.current_image:
            width, height = self.visualizer.original_size
            self.resolution_label.config(text=f"Resolution: {width}x{height}")
        else:
            self.resolution_label.config(text="Resolution: N/A")
            
        # Update current class
        if self.classes:
            current_class = self.classes[self.current_class_index]
            self.class_label.config(text=f"Class: {current_class}")
        else:
            self.class_label.config(text="Class: None")
            
        # Update progress
        total = len(self.image_files)
        current = self.current_index + 1 if self.image_files else 0
        self.progress_label.config(text=f"Progress: {current}/{total}")
        
        # Update progress bar
        self.progress_canvas.delete("all")
        if total > 0:
            canvas_width = self.progress_canvas.winfo_width()
            if canvas_width > 1:
                progress_width = int((current / total) * canvas_width)
                self.progress_canvas.create_rectangle(
                    0, 0, progress_width, 20, 
                    fill="blue", 
                    outline=""
                )
            
        # Update boxes list
        self.boxes_listbox.delete(0, tk.END)
        for i, box in enumerate(self.visualizer.boxes):
            class_name = self.classes[box['class_id']] if box['class_id'] < len(self.classes) else "Unknown"
            self.boxes_listbox.insert(tk.END, f"{i+1}. {class_name}")
            
    def on_box_select(self, event):
        """Handle box selection from listbox"""
        selection = self.boxes_listbox.curselection()
        if selection:
            index = selection[0]
            self.visualizer.select_box(index)
            
    def finish(self):
        """Clean up and close application"""
        if messagebox.askyesno("Confirm", "Are you sure you want to exit?"):
            self.root.destroy()


def main():
    root = tk.Tk()
    app = YOLOArchitect(root)
    root.mainloop()


if __name__ == "__main__":
    main()