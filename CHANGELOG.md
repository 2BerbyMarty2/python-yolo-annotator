# Changelog

All notable changes to YOLO Architect will be documented in this file.

## [1.0.0] - 2024

### Initial Release

#### Features
- ✅ Safe Mode architecture (read-only source files)
- ✅ Interactive bounding box drawing
- ✅ Multi-class support with easy switching
- ✅ Keyboard shortcuts for rapid workflow
- ✅ Dark mode UI with professional styling
- ✅ Real-time progress tracking
- ✅ Automatic file naming and organization
- ✅ YOLO format label generation
- ✅ Auto-generated data.yaml configuration
- ✅ Cross-platform support (Windows, macOS, Linux)

#### Core Components
- `main.py` - Application controller
- `visualizer.py` - Image display and box management
- `saver.py` - Safe file operations
- `yolo_config.py` - Configuration dialogs

#### Keyboard Shortcuts
- Enter/Space: Save and next
- Tab: Cycle classes
- Delete/Backspace: Remove/undo boxes

#### Output Structure
- Organized images/ and labels/ folders
- Standardized naming: `<name>_<date>_<index>`
- YOLO-compatible annotations

---

## Roadmap

### Planned Features (Future Versions)

#### Version 1.1.0 (Planned)
- [ ] Resume annotation from existing dataset
- [ ] Skip button for non-annotated images
- [ ] Undo/Redo stack for better error correction
- [ ] Export statistics and annotation report

#### Version 1.2.0 (Planned)
- [ ] Zoom and pan for high-resolution images
- [ ] Box overlap validation
- [ ] Minimum box size warnings
- [ ] Batch operations (delete all, skip all)

#### Version 1.3.0 (Planned)
- [ ] Class statistics dashboard
- [ ] Export to other formats (COCO, Pascal VOC)
- [ ] Import existing annotations
- [ ] Multi-image preview

#### Version 2.0.0 (Planned)
- [ ] AI-assisted pre-annotation
- [ ] Segmentation support (polygon annotations)
- [ ] Collaborative annotation (multi-user)
- [ ] Cloud storage integration

---

## Contributing

Want to see a feature? Open an issue or submit a pull request!

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

**Stay tuned for updates! 🚀**