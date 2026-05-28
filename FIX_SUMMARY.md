# FIX SUMMARY: MediaPipe Solutions API Error

## Problem
```
AttributeError: module 'mediapipe' has no attribute 'solutions'
```

## Root Cause
MediaPipe 0.10.31+ (including the installed 0.10.35) **removed the legacy Solutions API**. 
The codebase uses `mp.solutions.hands`, `mp.solutions.drawing_utils`, etc., which no 
longer exist in newer versions.

## Solution
Downgraded to MediaPipe 0.10.21 (the last version with the Solutions API) with 
compatible dependency versions:

| Package | Version | Reason |
|---------|---------|--------|
| mediapipe | 0.10.21 | Last version with `solutions` API |
| numpy | 1.26.4 | mediapipe requires numpy<2 |
| protobuf | 4.25.9 | mediapipe requires protobuf<5,>=4.25.3 |
| jax | 0.4.30 | Compatible with mediapipe 0.10.21 |
| jaxlib | 0.4.30 | Compatible with mediapipe 0.10.21 |
| opencv-python | 4.5.5.62 | Compatible with numpy 1.x |

## Verification
```bash
cd C:\Users\abika\Downloads\smart_vision_full
.venv\Scripts\python -c "from modules.gesture import GestureRecognizer; g = GestureRecognizer(); print('OK')"
```

Output:
```
GestureRecognizer initialized successfully
INFO: Created TensorFlow Lite XNNPACK delegate for CPU.
```

## Running the Application
```bash
cd C:\Users\abika\Downloads\smart_vision_full
.venv\Scripts\python main.py
```

## Documentation
- `requirements.txt` - pinned dependency versions for reproducible installs
- See: https://github.com/google-ai-edge/mediapipe/issues/6192 for more details

## Alternative (Future Migration)
To use newer MediaPipe versions, the code must be migrated from the Solutions API to 
the Tasks API:
- Replace `mp.solutions.hands.Hands()` → `HandLandmarker`
- Replace `mp.solutions.drawing_utils` → Tasks API drawing utilities
- See: https://ai.google.dev/edge/mediapipe/solutions/guide