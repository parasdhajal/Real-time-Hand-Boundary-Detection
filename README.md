# Real-Time Hand Boundary Detection System

A real-time hand tracking prototype using classical computer vision that detects when a user's hand approaches a virtual boundary on screen and triggers visual warnings. Built with OpenCV and NumPy—no MediaPipe or pose detection APIs required.

## Features

- **Real-time hand tracking** using classical computer vision techniques (no MediaPipe/OpenPose)
  - Color segmentation in YCrCb and HSV color spaces
  - Contour detection and convex hull analysis
  - Optical flow tracking for smooth hand movement
- **Virtual boundary** - A green rectangle drawn on screen representing the danger zone
- **Three-state system**:
  - **SAFE** (green) - Hand is comfortably far from the boundary
  - **WARNING** (yellow) - Hand is approaching the boundary
  - **DANGER** (red) - Hand is extremely close or touching the boundary
- **Visual feedback**:
  - Real-time state indicator
  - FPS counter
  - "DANGER DANGER" warning overlay when in danger state
  - Red-tinted overlay during danger state
- **Performance**: Targets ≥8 FPS on CPU-only execution

## Requirements

- Python 3.7+
- OpenCV 4.8+
- NumPy 1.24+
- Webcam/camera device

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the main application:
```bash
cd src
python main.py
```

2. Position your hand in front of the camera. The system will:
   - Detect your hand using color segmentation
   - Track your fingertip position
   - Display the current state (SAFE/WARNING/DANGER)
   - Show "DANGER DANGER" when your hand gets too close to the green boundary

3. Press 'q' to quit

## Technical Details

### Hand Detection
- Uses YCrCb and HSV color space segmentation to detect skin tones
- Morphological operations (opening/closing) to clean up the mask
- Finds the largest contour as the hand
- Estimates fingertip using distance transform and convex hull

### Tracking
- Optical flow (Lucas-Kanade) for smooth tracking between frames
- Exponential smoothing for stable fingertip position

### Distance Calculation
- Calculates minimum distance from fingertip to the virtual rectangle boundary
- Uses point-to-rectangle distance algorithm

### State Machine
- Distance thresholds:
  - WARNING: ≤150 pixels
  - DANGER: ≤60 pixels
- Hysteresis (3 frames) to prevent rapid state switching

## Architecture

```
src/
├── main.py           # Main application loop
├── capture.py        # Camera capture wrapper
├── detector.py       # Hand detection using color segmentation
├── tracker.py        # Optical flow tracking
├── geometry.py       # Distance calculation utilities
├── state_machine.py  # SAFE/WARNING/DANGER state logic
├── ui.py            # Visual overlay rendering
├── preprocess.py    # Image preprocessing (resize, blur)
└── utils.py         # Utility functions (Kalman filter, smoothing)
```

## Performance

The system is optimized for CPU-only execution:
- Frame resolution: 640x480
- Processing pipeline: resize → blur → mask → contour → tracking
- Typical FPS: 15-30 on modern CPUs

## Limitations

- Requires good lighting conditions for reliable hand detection
- Works best with clear contrast between hand and background
- Color-based detection may struggle with varying skin tones (calibration may be needed)

