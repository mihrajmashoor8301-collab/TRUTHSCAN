"""
Video Forensics Module
Handles video properties, frame extraction, and frame-to-frame analysis.
"""

import os
import tempfile

import cv2
import numpy as np


def analyze_video(video_bytes: bytes, num_frames: int = 5) -> dict:
    """
    Analyze a video file.

    Returns dict with:
    - fps: frames per second
    - frame_count: total frames
    - width, height: dimensions
    - duration: estimated duration in seconds
    - frames: list of numpy arrays (sample frames)
    - observations: list of observation strings
    """
    observations = []
    frames = []

    # Write bytes to temp file (OpenCV needs a file path)
    tmp_path = None
    try:
        tmp_file = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
        tmp_file.write(video_bytes)
        tmp_file.close()
        tmp_path = tmp_file.name

        cap = cv2.VideoCapture(tmp_path)

        if not cap.isOpened():
            observations.append("ERROR: Could not open video with OpenCV.")
            return {
                "fps": 0,
                "frame_count": 0,
                "width": 0,
                "height": 0,
                "duration": 0,
                "frames": [],
                "observations": observations,
            }

        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        duration = frame_count / fps if fps > 0 else 0

        observations.append(f"FPS: {fps:.2f}")
        observations.append(f"Frame count: {frame_count}")
        observations.append(f"Dimensions: {width} x {height}")
        observations.append(f"Estimated duration: {duration:.2f} seconds")

        # Extract evenly spaced frames
        if frame_count > 0 and frame_count > num_frames:
            step = frame_count // num_frames
            indices = [i * step for i in range(num_frames)]
        else:
            indices = list(range(min(frame_count, num_frames)))

        for idx in indices:
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ret, frame = cap.read()
            if ret:
                # Convert BGR to RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frames.append(frame_rgb)

        cap.release()

        observations.append(f"Extracted {len(frames)} frames for visual comparison.")
        observations.append(
            "Frame differences can result from scene changes, movement, or lighting — not proof of manipulation."
        )

    except Exception as e:
        observations.append(f"ERROR: {str(e)}")

    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

    return {
        "fps": fps if "fps" in dir() else 0,
        "frame_count": frame_count if "frame_count" in dir() else 0,
        "width": width if "width" in dir() else 0,
        "height": height if "height" in dir() else 0,
        "duration": duration if "duration" in dir() else 0,
        "frames": frames,
        "observations": observations,
    }


def frame_diff_metrics(frames: list[np.ndarray]) -> list[float]:
    """
    Compute simple mean absolute pixel difference between consecutive frames.
    Returns a list of diff values.
    """
    diffs = []
    for i in range(len(frames) - 1):
        diff = np.mean(
            np.abs(frames[i].astype(np.float64) - frames[i + 1].astype(np.float64))
        )
        diffs.append(diff)
    return diffs
