"""
YOLO Architect - Configuration Dialog
Handles class setup and data.yaml generation
"""

import tkinter as tk
from tkinter import messagebox


class YOLOConfigDialog:
    def __init__(self, parent):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Configure YOLO Classes")
        self.dialog.geometry("500x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center the dialog
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (400 // 2)
        self.dialog.geometry(f"500x400+{x}+{y}")
        
        # Result variables
        self.object_name = None
        self.classes = []
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI"""
        # Title
        title_label = tk.Label(
            self.dialog,
            text="YOLO Dataset Configuration",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=20)
        
        # Object name section
        name_frame = tk.Frame(self.dialog)
        name_frame.pack(fill=tk.X, padx=30, pady=10)
        
        tk.Label(
            name_frame,
            text="Object Name (for file naming):",
            font=("Arial", 11),
            anchor="w"
        ).pack(fill=tk.X, pady=(0, 5))
        
        self.name_entry = tk.Entry(
            name_frame,
            font=("Arial", 11)
        )
        self.name_entry.pack(fill=tk.X)
        self.name_entry.insert(0, "object")
        
        # Instructions
        instruction_label = tk.Label(
            self.dialog,
            text="Enter class names (one per line):",
            font=("Arial", 11),
            anchor="w"
        )
        instruction_label.pack(fill=tk.X, padx=30, pady=(20, 5))
        
        # Classes text area
        text_frame = tk.Frame(self.dialog)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=5)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.classes_text = tk.Text(
            text_frame,
            font=("Arial", 11),
            yscrollcommand=scrollbar.set,
            height=8
        )
        self.classes_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.classes_text.yview)
        
        # Example placeholder
        self.classes_text.insert("1.0", "cat\ndog\nperson")
        
        # Hint
        hint_label = tk.Label(
            self.dialog,
            text="Example: cat, dog, person (one per line)",
            font=("Arial", 9, "italic")
        )
        hint_label.pack(pady=5)
        
        # Buttons
        button_frame = tk.Frame(self.dialog)
        button_frame.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=self.cancel
        ).pack(side=tk.RIGHT, padx=5)
        
        tk.Button(
            button_frame,
            text="Save Configuration",
            command=self.save
        ).pack(side=tk.RIGHT, padx=5)
        
    def save(self):
        """Save the configuration"""
        # Get object name
        object_name = self.name_entry.get().strip()
        if not object_name:
            messagebox.showwarning("Warning", "Please enter an object name")
            return
            
        # Validate object name (no spaces or special characters)
        if not object_name.replace('_', '').replace('-', '').isalnum():
            messagebox.showwarning("Warning", "Object name should only contain letters, numbers, hyphens, and underscores")
            return
            
        # Get classes
        classes_text = self.classes_text.get("1.0", tk.END).strip()
        if not classes_text:
            messagebox.showwarning("Warning", "Please enter at least one class")
            return
            
        # Parse classes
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
        
        # Close dialog
        self.dialog.destroy()
        
    def cancel(self):
        """Cancel the dialog"""
        self.dialog.destroy()