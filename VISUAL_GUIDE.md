# YOLO Architect - Visual Usage Guide

## Application Layout

```
┌────────────────────────────────────────────────────────────────────────────┐
│  YOLO Architect (Safe Mode)                                                │
├────────────────────────────────────────────────────────────────────────────┤
│                                                                            │
│  [Select Source] [Select Dest] [Configure] [Save & Next]    [Done]       │
│                                                                            │
├──────────────────────────────────────────┬─────────────────────────────────┤
│                                          │  Dashboard                      │
│                                          ├─────────────────────────────────┤
│                                          │ File: image_001.jpg             │
│                                          │ Resolution: 1920x1080           │
│           Image Canvas Area              │ Class: cat                      │
│                                          │ Progress: 5/20                  │
│     (Draw boxes by click & drag)         │ ▓▓▓▓▓░░░░░░░░░░░                │
│                                          │                                 │
│                                          │ Bounding Boxes:                 │
│                                          │ ┌─────────────────────────────┐ │
│                                          │ │ 1. cat                      │ │
│                                          │ │ 2. dog                      │ │
│                                          │ │ 3. person                   │ │
│                                          │ └─────────────────────────────┘ │
└──────────────────────────────────────────┴─────────────────────────────────┘
```

## Workflow Diagram

```
START
  │
  ├─→ [Select Source Folder]
  │        │
  │        ├─→ Images Found? ─No─→ [Try Again]
  │        │
  │       Yes
  │        │
  ├─→ [Select Destination]
  │        │
  ├─→ [Configure Classes]
  │        │
  │   ┌────┴────┐
  │   │         │
  │   │  data.yaml
  │   │  Created
  │   │         │
  │   └────┬────┘
  │        │
  └─→ [ANNOTATION LOOP]
       │
       ├─→ Draw Bounding Box
       │        │
       │   ┌────┴────┐
       │   │ Need    │
       │   │ Another │──Yes─→ [Tab to Switch Class]
       │   │ Class?  │              │
       │   └────┬────┘              │
       │       No                   │
       │        │←──────────────────┘
       │        │
       ├─→ Press Enter (Save & Next)
       │        │
       │   ┌────┴────┐
       │   │  Copy   │
       │   │  Image  │
       │   └────┬────┘
       │        │
       │   ┌────┴────┐
       │   │  Create │
       │   │  Labels │
       │   └────┬────┘
       │        │
       │   ┌────┴────┐
       │   │  More   │
       │   │ Images? │──Yes─→ [Load Next]
       │   └────┬────┘              │
       │       No                   │
       │        │←──────────────────┘
       │        │
       ├─→ [Click Done]
       │
      END
```

## Annotation Process

```
Step 1: Position cursor at corner
  ┌─────────────────────┐
  │                     │
  │    ✗ (start)        │
  │                     │
  └─────────────────────┘

Step 2: Click and hold
  ┌─────────────────────┐
  │                     │
  │    ● (mouse down)   │
  │                     │
  └─────────────────────┘

Step 3: Drag to opposite corner
  ┌─────────────────────┐
  │    ●                │
  │     ╲               │
  │      ╲              │
  │       ╲             │
  │        ✗ (drag)     │
  └─────────────────────┘

Step 4: Release mouse
  ┌─────────────────────┐
  │    ┏━━━━━━━━┓       │
  │    ┃        ┃       │  ← Red box while
  │    ┃ Object ┃       │    drawing
  │    ┗━━━━━━━━┛       │
  └─────────────────────┘

Step 5: Box saved automatically
  ┌─────────────────────┐
  │    ┌────────┐       │
  │    │        │       │  ← Green box when
  │    │ Object │       │    saved
  │    └────────┘       │
  └─────────────────────┘
```

## Keyboard Shortcuts Workflow

```
┌──────────────┐
│ Draw Box     │
└──────┬───────┘
       │
       ├─→ Need different class?
       │        │
       │       Yes ──→ Press [Tab] ──→ Class Changes
       │        │                           │
       │       No                           │
       │        │←──────────────────────────┘
       │        │
       ├─→ Press [Enter]
       │        │
       │   ┌────┴────┐
       │   │  Image  │
       │   │  Saved  │
       │   └────┬────┘
       │        │
       │   ┌────┴────┐
       │   │  Next   │
       │   │  Image  │
       │   │ Loaded  │
       │   └────┬────┘
       │        │
       └────────┘

Mistake made?
       │
       ├─→ Wrong box?
       │        │
       │       Yes ──→ Click box in list
       │        │           │
       │        │           ├─→ Press [Delete]
       │        │           │
       │        │      Box Removed!
       │        │
       └────────┘
```

## Output Structure

```
destination_folder/
│
├── data.yaml
│   ├─→ Training configuration
│   └─→ Class definitions
│
├── images/
│   ├── drone_20231027_0.jpg  ◄─── Renamed copies
│   ├── drone_20231027_1.jpg      (Safe mode!)
│   ├── drone_20231027_2.jpg
│   └── ...
│
└── labels/
    ├── drone_20231027_0.txt  ◄─── YOLO format
    ├── drone_20231027_1.txt      (normalized)
    ├── drone_20231027_2.txt
    └── ...
```

## Label File Format

```
Example: drone_20231027_0.txt
┌──────────────────────────────────┐
│ 0 0.5125 0.4833 0.1250 0.2167   │ ◄── Fighter jet
│ 1 0.7500 0.6000 0.0800 0.1500   │ ◄── Bomber
│ 0 0.2250 0.3500 0.1100 0.1900   │ ◄── Fighter jet
└──────────────────────────────────┘
   │   │      │      │      │
   │   │      │      │      └─→ height (normalized)
   │   │      │      └────────→ width (normalized)
   │   │      └───────────────→ y_center (normalized)
   │   └──────────────────────→ x_center (normalized)
   └──────────────────────────→ class_id (0, 1, 2...)
```

## Color Coding

```
┌─────────────────────────────────────────┐
│                                         │
│  ┏━━━━━━━━┓  ← RED: Drawing in progress│
│  ┃        ┃                             │
│  ┗━━━━━━━━┛                             │
│                                         │
│  ┌────────┐  ← GREEN: Saved box        │
│  │        │                             │
│  └────────┘                             │
│                                         │
│  ┏━━━━━━━━┓  ← YELLOW: Selected box    │
│  ┃        ┃     (for deletion)          │
│  ┗━━━━━━━━┛                             │
│                                         │
└─────────────────────────────────────────┘
```

## Class Cycling

```
Classes: [cat, dog, person]

Current: cat
         ▲
         │
Press [Tab]
         │
         ▼
Current: dog
         ▲
         │
Press [Tab]
         │
         ▼
Current: person
         ▲
         │
Press [Tab]
         │
         ▼
Current: cat  ← (cycles back)
```

---

**Master these patterns and you'll be annotating at lightning speed! ⚡**