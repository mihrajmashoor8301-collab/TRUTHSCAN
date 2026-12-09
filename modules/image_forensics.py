"""
Image Forensics Module
Handles metadata extraction, SHA-256 hashing, and Error Level Analysis (ELA).
"""

import hashlib
import io

import numpy as np
from PIL import Image, ExifTags


def compute_sha256(data: bytes) -> str:
    """Compute SHA-256 hash of raw file bytes."""
    return hashlib.sha256(data).hexdigest()


def extract_metadata(img: Image.Image) -> dict:
    """Extract EXIF metadata from a Pillow image. Returns dict of tag -> value."""
    metadata = {}
    try:
        exif = img.getexif()
        if exif:
            for tag_id, value in exif.items():
                tag = ExifTags.TAGS.get(tag_id, f"Tag_{tag_id}")
                metadata[tag] = str(value)
    except Exception:
        pass
    return metadata


def create_ela(image_path: bytes, quality: int = 75) -> np.ndarray:
    """
    Create an Error Level Analysis image.

    Process:
    1. Re-save the image as JPEG at the given quality.
    2. Subtract the original (as JPEG-compressed) from the saved version.
    3. Amplify the differences for visibility.

    Returns an ELA-enhanced image array (float -> uint8).
    """
    try:
        original = Image.open(io.BytesIO(image_path)).convert("RGB")

        # Re-save as JPEG at given quality
        compressed = io.BytesIO()
        original.save(compressed, format="JPEG", quality=quality)
        compressed.seek(0)
        compressed_img = Image.open(compressed).convert("RGB")

        # Compute difference
        orig_arr = np.array(original, dtype=np.float64)
        comp_arr = np.array(compressed_img, dtype=np.float64)

        diff = np.abs(orig_arr - comp_arr)

        # Amplify differences (multiply by a factor)
        amplification_factor = 10
        diff = diff * amplification_factor
        diff = np.clip(diff, 0, 255).astype(np.uint8)

        return diff
    except Exception:
        return np.zeros((100, 100, 3), dtype=np.uint8)


def analyze_image(image_bytes: bytes) -> dict:
    """
    Full image forensics analysis.

    Returns dict with:
    - filename (set externally)
    - sha256: hash string
    - metadata: dict of EXIF fields
    - ela_image: numpy array of ELA visualization
    - observations: list of observation strings
    - dimensions: (width, height)
    - mode: color mode string
    """
    observations = []

    # Hash
    sha256 = compute_sha256(image_bytes)

    # Open image
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    width, height = img.size
    mode = img.mode

    # Metadata
    metadata = extract_metadata(img)

    # ELA
    ela_arr = create_ela(image_bytes)

    # Observations
    observations.append(f"SHA-256 hash computed: {sha256[:32]}...")
    observations.append(f"Image dimensions: {width} x {height}, mode: {mode}")

    if metadata:
        observations.append(f"Metadata fields found: {len(metadata)}")
        # Check for suspicious metadata
        suspicious_keys = {"Software", "DateTime", "GPSLatitude", "GPSLongitude"}
        found_suspicious = suspicious_keys & set(metadata.keys())
        if found_suspicious:
            observations.append(
                f"Metadata fields present: {', '.join(found_suspicious)}"
            )
    else:
        observations.append("No EXIF metadata found (common for web-sourced images).")

    observations.append(
        "ELA differences visible; this alone does not establish manipulation."
    )
    observations.append("ELA is affected by compression and editing history.")

    return {
        "sha256": sha256,
        "metadata": metadata,
        "ela_image": ela_arr,
        "observations": observations,
        "dimensions": (width, height),
        "mode": mode,
    }
