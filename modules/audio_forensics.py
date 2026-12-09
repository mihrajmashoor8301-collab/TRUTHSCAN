"""
Audio Forensics Module
Handles waveform and spectrogram generation for audio files.
Supports: WAV, MP3, OGG, FLAC, M4A, AAC, and more (via ffmpeg if available).
"""

import os
import tempfile
import subprocess

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.io import wavfile


# Supported formats by extension
SUPPORTED_EXTENSIONS = {
    ".wav",
    ".mp3",
    ".ogg",
    ".flac",
    ".m4a",
    ".aac",
    ".wma",
    ".opus",
    ".aiff",
    ".aif",
}


def get_ffmpeg_path():
    """Check if ffmpeg is available."""
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            text=True,
            check=True,
        )
        return "ffmpeg"
    except (FileNotFoundError, subprocess.SubprocessError):
        return None


def convert_to_wav(audio_bytes: bytes, input_ext: str, tmp_dir: str) -> tuple[str, int]:
    """
    Convert audio to WAV format using ffmpeg.
    Returns (wav_path, sample_rate).
    """
    ffmpeg = get_ffmpeg_path()
    if not ffmpeg:
        raise RuntimeError(
            "ffmpeg is not installed. Please install ffmpeg to support MP3, OGG, FLAC, and other audio formats.\n"
            "On Ubuntu: sudo apt install ffmpeg\n"
            "On macOS: brew install ffmpeg\n"
            "On Windows: Download from https://ffmpeg.org/download.html"
        )

    # Create temp files
    input_ext = input_ext.lower().lstrip(".")
    in_path = os.path.join(tmp_dir, f"input.{input_ext}")
    out_path = os.path.join(tmp_dir, "output.wav")

    with open(in_path, "wb") as f:
        f.write(audio_bytes)

    # Convert to WAV (44100 Hz, 16-bit PCM)
    cmd = [
        ffmpeg,
        "-i",
        in_path,
        "-ar",
        "44100",
        "-ac",
        "1",
        "-sample_fmt",
        "s16",
        "-y",
        out_path,
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg conversion failed: {result.stderr}")

    return out_path, 44100


def load_audio(
    audio_bytes: bytes, filename: str = None, sample_rate_override: int = None
) -> tuple[np.ndarray, int]:
    """
    Load audio data from bytes.
    Returns (samples_array, sample_rate).
    Supports WAV natively, and other formats via ffmpeg.
    """
    tmp_dir = None
    tmp_path = None

    try:
        # Determine file extension
        if filename:
            ext = os.path.splitext(filename)[1].lower()
        else:
            # Try to detect from content (simple heuristic)
            ext = ".wav"  # Default

        ext = ext.lower().lstrip(".")

        # If WAV, use scipy directly
        if ext == "wav":
            tmp_file = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
            tmp_file.write(audio_bytes)
            tmp_file.close()
            tmp_path = tmp_file.name

            rate, data = wavfile.read(tmp_path)

        # Otherwise, use ffmpeg to convert
        else:
            tmp_dir = tempfile.mkdtemp()
            tmp_path, rate = convert_to_wav(audio_bytes, ext, tmp_dir)

            if not os.path.exists(tmp_path):
                raise RuntimeError(f"Converted file not found: {tmp_path}")

            rate, data = wavfile.read(tmp_path)

        # Normalize to float
        if data.dtype == np.int16:
            data = data.astype(np.float64) / 32768.0
        elif data.dtype == np.int32:
            data = data.astype(np.float64) / 2147483648.0
        elif data.dtype == np.uint8:
            data = (data.astype(np.float64) - 128.0) / 128.0
        else:
            data = data.astype(np.float64)

        # Stereo -> mono (average)
        if data.ndim == 2:
            data = np.mean(data, axis=1)

        if sample_rate_override:
            rate = sample_rate_override

        return data, rate

    finally:
        # Cleanup
        if tmp_path and os.path.exists(tmp_path) and tmp_dir is None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

        if tmp_dir and os.path.exists(tmp_dir):
            try:
                import shutil

                shutil.rmtree(tmp_dir, ignore_errors=True)
            except Exception:
                pass


def generate_waveform(samples: np.ndarray, sample_rate: int) -> plt.Figure:
    """Generate a waveform plot."""
    fig, ax = plt.subplots(figsize=(12, 3))
    time = np.linspace(0, len(samples) / sample_rate, len(samples))
    ax.plot(time, samples, linewidth=0.5, color="#1f77b4")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude")
    ax.set_title("Audio Waveform")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    return fig


def generate_spectrogram(samples: np.ndarray, sample_rate: int) -> plt.Figure:
    """Generate a spectrogram plot using STFT."""
    fig, ax = plt.subplots(figsize=(12, 4))

    ax.specgram(
        samples,
        Fs=sample_rate,
        NFFT=1024,
        noverlap=512,
        cmap="viridis",
    )
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Frequency (Hz)")
    ax.set_title("Audio Spectrogram")
    plt.tight_layout()
    return fig


def compare_audio(
    sample_a: np.ndarray, rate_a: int, sample_b: np.ndarray, rate_b: int
) -> dict:
    """
    Compare two audio samples. Returns comparison metrics.
    Note: This is a demonstration tool, not a definitive voice cloning detector.
    """
    observations = []

    # Normalize lengths for comparison
    min_len = min(len(sample_a), len(sample_b))
    if min_len > 0:
        a = sample_a[:min_len]
        b = sample_b[:min_len]

        # RMS difference
        rms_a = np.sqrt(np.mean(a**2))
        rms_b = np.sqrt(np.mean(b**2))
        rms_diff = abs(rms_a - rms_b)

        # Cross-correlation
        from scipy.signal import correlate

        corr = correlate(a, b, mode="full")
        max_corr = np.max(np.abs(corr)) if len(corr) > 0 else 0

        observations.append(f"RMS (Sample A): {rms_a:.4f}")
        observations.append(f"RMS (Sample B): {rms_b:.4f}")
        observations.append(f"RMS difference: {rms_diff:.4f}")
        observations.append(
            "Waveform and spectrogram patterns do not prove whether a voice is cloned."
        )
    else:
        observations.append("Audio samples too short for comparison.")

    return {"observations": observations}


def analyze_audio(audio_bytes: bytes, filename: str = None) -> dict:
    """
    Full audio forensics analysis.

    Returns dict with:
    - samples: numpy array
    - sample_rate: int
    - duration: float
    - waveform_fig: matplotlib Figure
    - spectrogram_fig: matplotlib Figure
    - observations: list of observation strings
    - format: detected format
    """
    observations = []
    duration = 0

    try:
        samples, sample_rate = load_audio(audio_bytes, filename)
        duration = len(samples) / sample_rate

        # Detect format
        if filename:
            ext = os.path.splitext(filename)[1].lower().lstrip(".")
            format_name = ext.upper()
        else:
            format_name = "WAV"

        observations.append(f"Format: {format_name}")
        observations.append(f"Sample rate: {sample_rate} Hz")
        observations.append(f"Duration: {duration:.2f} seconds")
        observations.append(f"Samples: {len(samples)}")

        waveform_fig = generate_waveform(samples, sample_rate)
        spectrogram_fig = generate_spectrogram(samples, sample_rate)

        observations.append(
            "Spectrogram displays signal characteristics; it cannot by itself establish whether a voice is AI-generated."
        )

    except Exception as e:
        observations.append(f"ERROR loading audio: {str(e)}")
        samples = np.zeros(100)
        sample_rate = 44100
        waveform_fig = plt.figure()
        spectrogram_fig = plt.figure()

    return {
        "samples": samples,
        "sample_rate": sample_rate,
        "duration": duration,
        "waveform_fig": waveform_fig,
        "spectrogram_fig": spectrogram_fig,
        "observations": observations,
    }
