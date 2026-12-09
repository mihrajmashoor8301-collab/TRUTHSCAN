"""Generate sample media files for TRUTHSCAN AI demonstration."""

import os
import wave
import struct
import numpy as np
from PIL import Image

SAMPLE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(SAMPLE_DIR, "samples", "images")
VIDEOS_DIR = os.path.join(SAMPLE_DIR, "samples", "videos")
AUDIO_DIR = os.path.join(SAMPLE_DIR, "samples", "audio")

os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(VIDEOS_DIR, exist_ok=True)
os.makedirs(AUDIO_DIR, exist_ok=True)


def create_sample_image():
    """Create a sample test image with a pattern."""
    img = Image.new("RGB", (800, 600), color=(240, 240, 240))

    # Draw some shapes
    from PIL import ImageDraw

    draw = ImageDraw.Draw(img)

    # Colored rectangle
    draw.rectangle(
        [100, 100, 300, 250], fill=(255, 100, 100), outline=(200, 50, 50), width=3
    )

    # Circle
    draw.ellipse(
        [400, 150, 600, 350], fill=(100, 150, 255), outline=(50, 100, 200), width=3
    )

    # Text
    draw.text((50, 450), "TRUTHSCAN AI - Sample Image", fill=(50, 50, 50))
    draw.text((50, 480), "This is a demonstration sample file.", fill=(100, 100, 100))

    img.save(os.path.join(IMAGES_DIR, "sample_image.jpg"), format="JPEG", quality=95)
    print(f"Created: {IMAGES_DIR}/sample_image.jpg")

    # Also create a version with EXIF-like data

    img2 = Image.new("RGB", (640, 480), color=(220, 230, 240))
    draw2 = ImageDraw.Draw(img2)
    draw2.text((30, 30), "Sample Image 2", fill=(30, 30, 30))
    img2.save(os.path.join(IMAGES_DIR, "sample_image_2.jpg"), format="JPEG", quality=85)
    print(f"Created: {IMAGES_DIR}/sample_image_2.jpg")


def create_sample_video():
    """Create a short sample video using OpenCV."""
    import cv2

    width, height = 640, 480
    fps = 30.0
    duration = 3  # seconds
    total_frames = int(fps * duration)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(
        os.path.join(VIDEOS_DIR, "sample_video.mp4"),
        fourcc,
        fps,
        (width, height),
    )

    for i in range(total_frames):
        # Create a frame with moving circle
        frame = np.ones((height, width, 3), dtype=np.uint8) * 220

        # Moving circle
        cx = int(320 + 200 * np.sin(2 * np.pi * i / total_frames))
        cy = 240
        cv2.circle(frame, (cx, cy), 50, (100, 150, 255), -1)
        cv2.circle(frame, (cx, cy), 50, (50, 100, 200), 3)

        # Moving text
        text = f"Frame {i + 1}"
        cv2.putText(frame, text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (30, 30, 30), 2)

        out.write(frame)

    out.release()
    print(f"Created: {VIDEOS_DIR}/sample_video.mp4")


def create_sample_audio():
    """Create sample WAV audio files."""
    sample_rate = 44100
    duration = 2  # seconds

    t = np.linspace(0, duration, int(sample_rate * duration), False)

    # Sample 1: Simple tone (genuine-like)
    freq1 = 440
    samples1 = 0.3 * np.sin(2 * np.pi * freq1 * t)
    samples1_int = (samples1 * 32767).astype(np.int16)

    with wave.open(os.path.join(AUDIO_DIR, "sample_audio_genuine.wav"), "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        f.writeframes(samples1_int.tobytes())

    print(f"Created: {AUDIO_DIR}/sample_audio_genuine.wav")

    # Sample 2: Slightly different tone (synthetic-like)
    freq2 = 440 * 1.01  # slightly off frequency
    samples2 = 0.3 * np.sin(2 * np.pi * freq2 * t)
    samples2_int = (samples2 * 32767).astype(np.int16)

    with wave.open(os.path.join(AUDIO_DIR, "sample_audio_synthetic.wav"), "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        f.writeframes(samples2_int.tobytes())

    print(f"Created: {AUDIO_DIR}/sample_audio_synthetic.wav")


if __name__ == "__main__":
    create_sample_image()
    create_sample_video()
    create_sample_audio()
    print("\nAll sample files created successfully!")
