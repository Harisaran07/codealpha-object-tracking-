# Object Detection and Tracking (Task 4)

This project implements real-time object detection and tracking using OpenCV and the YOLOv8 model from Ultralytics. The system captures video input (from a webcam or a video file), processes each frame to detect objects, and applies tracking algorithms to display the output with bounding boxes, labels, and tracking IDs in real-time.

## Features
- Real-time video input using OpenCV.
- High-performance object detection using YOLOv8.
- Object tracking using BoT-SORT (default) or ByteTrack algorithms.
- Automatic download of the `yolov8n.pt` pre-trained model on the first run.
- Real-time visualization of bounding boxes, confidence scores, and persistent tracking IDs.

## Requirements

The requirements are listed in `requirements.txt`. To install them, run:
```bash
pip install -r requirements.txt
```
*Note: Make sure you have a working Python environment (3.8+ recommended).*

## Usage

You can run the script using your default webcam or provide a path to a video file.

### Running with a Webcam
To run the object tracker using your default webcam:
```bash
python object_tracker.py
```

### Running with a Video File
To run the object tracker on a specific video file:
```bash
python object_tracker.py --source "path/to/your/video.mp4"
```

### Changing the Tracking Algorithm
By default, the script uses `botsort` (an advanced SORT variant). You can switch to `bytetrack` by using the `--tracker` argument:
```bash
python object_tracker.py --tracker bytetrack.yaml
```

## How it Works
1. **Video Capture**: OpenCV's `VideoCapture` is used to capture frames sequentially.
2. **Object Detection & Tracking**: The `ultralytics.YOLO.track()` method is called for each frame. It handles both detecting objects (like cars, people, etc.) and assigning unique, persistent tracking IDs to them across frames.
3. **Visualization**: The `.plot()` method automatically draws bounding boxes, labels, and IDs onto the frame.
4. **Display**: The processed frame is displayed in real-time using OpenCV's `imshow`. Press the `q` key to stop the application.
