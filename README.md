# YOLO Architect (Safe Mode)

> **A professional, non-destructive desktop application for rapid YOLO dataset creation.**

**YOLO Architect** is a Python-based annotation tool designed specifically for computer vision workflows. Unlike other labelers, it prioritizes **Data Safety**: it never modifies your source images. Instead, it reads from a source and constructs a clean, standardized dataset in a separate destination folder.


---

## 🎯 Key Features

### 🛡️ Safe Mode Architecture

* **Read-Only Source:** Your original image library is never touched, renamed, or deleted.
* **Safe Export:** Images are copied to the destination only when processed.
* **Zero Corruption:** Eliminates the risk of accidental data loss during tagging.

### ⚡ Rapid Workflow

* **Smart Shortcuts:** Optimized keybindings (`Space`, `Tab`, `Enter`) for high-speed labeling.
* **Auto-Advance:** Automatically saves and loads the next image upon confirmation.
* **Visual Feedback:** Real-time bounding box visualization with undo capabilities.

### 🎨 Professional UI

* **Dark Mode:** A modern, high-contrast interface designed to reduce eye strain.
* **Live Dashboard:** Sidebar displays real-time stats, image resolution, and active box lists.
* **Responsive Canvas:** Auto-scales high-res images to fit your screen without distortion.

### 📂 Smart Organization

* **Auto-Renaming:** Outputs files as `<object-name>_<date>_<index>.jpg` to prevent duplicates.
* **YOLO Ready:** Generates standardized `.txt` labels with normalized coordinates ().
* **Auto-Config:** Automatically generates the `data.yaml` required for YOLOv5/v8 training.

---

## 🚀 Installation

### Prerequisites

* **Python 3.6+**
* **Pip** (Python Package Installer)

### Setup Steps

1. **Clone the Repository**
```bash
git clone https://github.com/yourusername/yolo-architect.git
cd yolo-architect

```


2. **Install Dependencies**
The only external requirement is `Pillow` for image processing.
```bash
pip install Pillow

```


3. **Run the Application**
```bash
python main.py

```



---

## 📖 Quick Start Guide

1. **Launch:** Run `python main.py`.
2. **Select Source:** Choose the folder containing your raw/messy images.
3. **Select Destination:** Choose an empty folder where you want the clean dataset to be built.
4. **Configure:**
* Enter a **Project Name** (e.g., `drone`, `car`).
* Define your **Classes** (e.g., `0: cat`, `1: dog`) in the popup.


5. **Annotate:**
* Draw boxes using the mouse.
* Press **`Tab`** to switch classes.
* Press **`Space`** or **`Enter`** to save and go to the next image.


6. **Finish:** Click **Done** to finalize the session.

---

## 🎮 Controls & Shortcuts

| Key / Action | Function |
| --- | --- |
| **`Enter`** / **`Space`** | **Save** current image and load **Next** |
| **`Tab`** | **Cycle** through defined classes (e.g., 0 → 1 → 2) |
| **`Delete`** | Delete the **selected** box from the sidebar list |
| **`Backspace`** | **Undo** the last drawn box |
| **Left Click + Drag** | Draw a bounding box |

---

## 📁 Output Structure

The application automatically structures your data for YOLO training:

```text
Destination_Folder/
│
├── data.yaml            # Auto-generated config for AI training
│
├── images/              # Renamed, safe copies of your images
│   ├── drone_20231027_0.jpg
│   ├── drone_20231027_1.jpg
│   └── ...
│
└── labels/              # Corresponding YOLO annotation files
    ├── drone_20231027_0.txt
    ├── drone_20231027_1.txt
    └── ...

```

### Label Format (`.txt`)

Each text file uses standard YOLO normalized coordinates:

```text
<class_id> <x_center> <y_center> <width> <height>

```

---

## 🏗 Project Architecture

The application is modularized for maintainability:

| Module | Description |
| --- | --- |
| **`main.py`** | **The Controller:** Manages the UI window, user input, and app lifecycle. |
| **`visualizer.py`** | **The View:** Handles image rendering, resizing, and drawing graphics on the canvas. |
| **`saver.py`** | **The Backend:** Handles file I/O, safe copying, renaming, and coordinate normalization. |
| **`yolo_config.py`** | **The Config:** Manages the setup dialogs for class names and YAML generation. |

---

## 🔧 Troubleshooting

* **`ModuleNotFoundError: No module named 'PIL'`**
* *Solution:* You skipped the installation step. Run `pip install Pillow`.


* **Images look distorted or don't load**
* *Solution:* Ensure your source folder contains valid image formats (`.jpg`, `.png`, `.bmp`, `.webp`).


* **Tkinter errors on Linux**
* *Solution:* You may need to install the system-level library: `sudo apt-get install python3-tk`.



---

## 🤝 Acknowledgments

* **Google Gemini:** Code generation, architectural advice, and documentation assistance provided by Google Gemini.
* **Pillow (PIL):** Used for robust image processing.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](https://www.google.com/search?q=LICENSE) file for details.

---

> **Built for the Computer Vision Community.**
> If you find this tool useful, please star the repository! ⭐
