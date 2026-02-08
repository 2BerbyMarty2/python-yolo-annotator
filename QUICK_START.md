# YOLO Architect - Quick Start Guide

## Get Started in 3 Minutes! ⚡

### Installation (30 seconds)

```bash
# Install the only dependency
pip install Pillow

# Verify installation
python -c "from PIL import Image; print('✓ Ready to go!')"
```

### First Annotation Session (2 minutes)

1. **Run the app**
   ```bash
   python main.py
   ```

2. **Setup (click these in order)**
   - `Select Source Folder` → Pick folder with your images
   - `Select Destination Folder` → Pick where to save results
   - `Configure Classes` → Enter object name and class names

3. **Annotate**
   - Draw boxes by clicking and dragging
   - Press `Tab` to switch classes
   - Press `Enter` to save and move to next image

4. **Done!**
   - Click `Done` when finished
   - Find your dataset in the destination folder

## Common Workflows

### Single Class (e.g., Face Detection)
```
Object Name: face
Classes:
  face
```

### Multi-Class (e.g., Vehicle Detection)
```
Object Name: vehicle
Classes:
  car
  truck
  bus
  motorcycle
```

### Complex Project (e.g., Drone Recognition)
```
Object Name: drone
Classes:
  quadcopter
  fixed_wing
  helicopter
  racing_drone
```

## Keyboard Shortcuts Cheat Sheet

```
┌─────────────┬──────────────────────────┐
│ Key         │ Action                   │
├─────────────┼──────────────────────────┤
│ Enter       │ Save & Next              │
│ Space       │ Save & Next (alt)        │
│ Tab         │ Switch Class             │
│ Delete      │ Remove Box               │
│ Backspace   │ Undo Last                │
└─────────────┴──────────────────────────┘
```

## Pro Tips 🎯

1. **Speed**: Use `Enter` + `Tab` combo for rapid annotation
2. **Precision**: Zoom your screen if needed (OS-level zoom)
3. **Organization**: Use descriptive object names (e.g., "cat" not "obj")
4. **Safety**: Your source images are NEVER modified

## Output Files

After annotation, you'll have:

```
your_destination_folder/
├── data.yaml           ← Training config
├── images/             ← Your annotated images
└── labels/             ← YOLO format labels
```

Use these directly with:
- YOLOv5
- YOLOv8
- YOLOv9
- Ultralytics YOLO
- Any YOLO training framework

## Need Help?

- **Images not loading?** Check file format (JPG, PNG, BMP, TIFF, WEBP)
- **No boxes visible?** Configure classes first
- **Pillow error?** Run `pip install Pillow`

---

**You're ready to create world-class datasets! 🚀**