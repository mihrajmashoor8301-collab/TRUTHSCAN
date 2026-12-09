"""
Audio Forensics Module
Handles waveform and spectrogram generation for audio files.
"""

import os
import tempfile

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.io import wavfile


def load_audio(
    audio_bytes: bytes, sample_rate_override: int = None
) -> tuple[np.ndarray, int]:
    """
    Load audio data from bytes.
    Returns (samples_array, sample_rate).
    Handles WAV format primarily.
    """
    tmp_path = None
    try:
        tmp_file = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        tmp_file.write(audio_bytes)
        tmp_file.close()
        tmp_path = tmp_file.name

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
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.unlink(tmp_path)
            except OSError:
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

    # Use scipy's spectrogram via matplotlib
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


def analyze_audio(audio_bytes: bytes) -> dict:
    """
    Full audio forensics analysis.

    Returns dict with:
    - samples: numpy array
    - sample_rate: int
    - duration: float
    - waveform_fig: matplotlib Figure
    - spectrogram_fig: matplotlib Figure
    - observations: list of observation strings
    """
    observations = []

    try:
        samples, sample_rate = load_audio(audio_bytes)
        duration = len(samples) / sample_rate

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
        "duration": duration if "duration" in dir() else 0,
        "waveform_fig": waveform_fig,
        "spectrogram_fig": spectrogram_fig,
        "observations": observations,
    }
