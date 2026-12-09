"""
TRUTHSCAN — Main Streamlit Application
Digital Forensics Demonstration

MES College of Engineering, Kuttippuram
CLICK – Community Led Initiative for Cyber Resilient Keralam
"""

import io
import os
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
from PIL import Image

from modules.image_forensics import analyze_image
from modules.video_forensics import analyze_video, frame_diff_metrics
from modules.audio_forensics import analyze_audio, load_audio, compare_audio
from modules.evidence_report import generate_report
from theme import (
    inject_css,
    sidebar_nav,
    hero_header,
    hero_header_with_logo,
    page_header,
    module_card,
    home_logo,
)

# ─── Page Config ───────────────────────────────────────────────
# NOTE: initial_sidebar_state is intentionally NOT set to "expanded".
# Forcing it open overrides the user's collapse choice and makes the
# reopen button vanish on rerun. Leaving it unset lets Streamlit persist
# the user's collapse/expand state across reruns and page loads.
st.set_page_config(
    page_title="TRUTHSCAN",
    page_icon="🔍",
    layout="wide",
)

# ─── Inject Theme ──────────────────────────────────────────────
inject_css()

# ─── Session State ─────────────────────────────────────────────
if "results" not in st.session_state:
    st.session_state.results = []

if "audio_compare_a" not in st.session_state:
    st.session_state.audio_compare_a = None
if "audio_compare_b" not in st.session_state:
    st.session_state.audio_compare_b = None

# Persist uploaded media so previews survive navigation between modules
# and the Evidence Report page (Streamlit uploaders lose their file on
# rerun/page switch otherwise).
if "img_upload_bytes" not in st.session_state:
    st.session_state.img_upload_bytes = None
if "img_upload_name" not in st.session_state:
    st.session_state.img_upload_name = None
if "vid_upload_bytes" not in st.session_state:
    st.session_state.vid_upload_bytes = None
if "vid_upload_name" not in st.session_state:
    st.session_state.vid_upload_name = None
if "aud_upload_bytes" not in st.session_state:
    st.session_state.aud_upload_bytes = None
if "aud_upload_name" not in st.session_state:
    st.session_state.aud_upload_name = None

# ─── Pages ─────────────────────────────────────────────────────
PAGES = [
    "Home",
    "Image Forensics",
    "Video Forensics",
    "Audio Forensics",
    "Evidence Report",
    "About",
]

# Determine current page
if "page_override" in st.session_state and st.session_state.page_override in PAGES:
    st.session_state.current_page = st.session_state.page_override
    del st.session_state.page_override

page = st.session_state.get("current_page", "Home")

# ─── Sidebar Navigation ────────────────────────────────────────
selected_page = sidebar_nav(PAGES, page)

# Update current page if navigation changed
if selected_page != page:
    st.session_state.current_page = selected_page
    page = selected_page
    st.rerun()

# ─── HOME PAGE ─────────────────────────────────────────────────
if page == "Home":
    hero_header_with_logo(
        "TRUTHSCAN",
        "DIGITAL FORENSICS",
        "See it. Scan it. Verify it.",
    )

    st.markdown(
        "**MES College of Engineering, Kuttippuram** — "
        "CLICK District Conclave, 11 December 2026"
    )
    st.divider()

    row1_col1, row1_col2 = st.columns(2)
    row2_col1, row2_col2 = st.columns(2)

    module_card(
        row1_col1,
        "icon_image.svg",
        "Image Forensics",
        "SHA-256 hash, EXIF metadata, and Error Level Analysis for image inspection.",
        key="card_image",
        page_name="Image Forensics",
    )
    module_card(
        row1_col2,
        "icon_video.svg",
        "Video Forensics",
        "Frame extraction, timeline review, and frame-to-frame difference analysis.",
        key="card_video",
        page_name="Video Forensics",
    )
    module_card(
        row2_col1,
        "icon_audio.svg",
        "Audio Forensics",
        "Waveform, spectrogram, and side-by-side audio signal comparison.",
        key="card_audio",
        page_name="Audio Forensics",
    )
    module_card(
        row2_col2,
        "icon_report.svg",
        "Evidence Report",
        "Download a clear PDF summary of the collected screening observations.",
        key="card_report",
        page_name="Evidence Report",
    )

    st.divider()

    st.warning(
        "**Safety Note:** This is an educational screening and forensic-awareness "
        "demonstration, **not** a certified forensic product. Metadata, ELA, waveform "
        "and frame comparisons do **not** prove that a file is genuine or fake."
    )

    st.divider()
    st.subheader("How to Use")
    st.markdown("""
    1. Click a module card above or use the sidebar.
    2. Upload a sample file (image, video, or audio).
    3. Review the forensic indicators and observations.
    4. Go to **Evidence Report** to download a PDF summary.
    """)

# ─── IMAGE FORENSICS ───────────────────────────────────────────
elif page == "Image Forensics":
    home_logo()
    page_header(
        "Forensic Module",
        "Image Forensics",
        "Upload an image to examine metadata, compute its hash, and visualize compression artifacts.",
    )

    uploaded = st.file_uploader(
        "Upload Image (JPG, JPEG, PNG)",
        type=["jpg", "jpeg", "png"],
        key="img_uploader",
    )

    # Persist the uploaded bytes + name in session state so the preview and
    # analysis survive navigation between modules and the Evidence Report.
    if uploaded is not None:
        if (
            st.session_state.img_upload_name != uploaded.name
            or st.session_state.img_upload_bytes is None
        ):
            st.session_state.img_upload_bytes = uploaded.read()
            st.session_state.img_upload_name = uploaded.name
        image_bytes = st.session_state.img_upload_bytes
        st.divider()

        try:
            img = Image.open(io.BytesIO(image_bytes))
            results = analyze_image(image_bytes)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Original Image")
                st.image(img, width="stretch")

            with col2:
                st.subheader("Error Level Analysis (ELA)")
                st.image(results["ela_image"], width="stretch")
                st.caption(
                    "ELA re-saves the image as JPEG and highlights compression "
                    "differences. Areas with different compression history show "
                    "brighter/darker regions. **Not a standalone detector.**"
                )

            st.divider()

            st.subheader("File Integrity")
            st.code(f"SHA-256: {results['sha256']}", language=None)

            st.subheader("EXIF Metadata")
            if results["metadata"]:
                meta_df = list(results["metadata"].items())
                for key, value in meta_df:
                    st.text(f"{key}: {value}")
            else:
                st.info(
                    "No EXIF metadata available. This is common for web-sourced or edited images."
                )

            st.subheader("Observations")
            for obs in results["observations"]:
                st.markdown(f"- {obs}")

            st.session_state.results.append(
                {
                    "filename": uploaded.name,
                    "module": "Image",
                    "sha256": results["sha256"],
                    "metadata": results["metadata"],
                    "observations": results["observations"],
                    "extra": {
                        "Dimensions": f"{results['dimensions'][0]} x {results['dimensions'][1]}",
                        "Mode": results["mode"],
                    },
                }
            )

        except Exception as e:
            st.error(f"Error processing image: {str(e)}")

# ─── VIDEO FORENSICS ───────────────────────────────────────────
elif page == "Video Forensics":
    home_logo()
    page_header(
        "Forensic Module",
        "Video Forensics",
        "Upload a short video to examine properties and extract frames for visual inspection.",
    )

    uploaded = st.file_uploader(
        "Upload Video (MP4, MOV, AVI)",
        type=["mp4", "mov", "avi"],
        key="vid_uploader",
    )

    num_frames = st.slider("Number of frames to extract", 3, 10, 5)

    if uploaded is not None:
        if (
            st.session_state.vid_upload_name != uploaded.name
            or st.session_state.vid_upload_bytes is None
        ):
            st.session_state.vid_upload_bytes = uploaded.read()
            st.session_state.vid_upload_name = uploaded.name
        video_bytes = st.session_state.vid_upload_bytes
        st.divider()

        try:
            results = analyze_video(video_bytes, num_frames=num_frames)

            st.subheader("Video Properties")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("FPS", f"{results['fps']:.1f}")
            col2.metric("Frames", str(results["frame_count"]))
            col3.metric("Resolution", f"{results['width']}×{results['height']}")
            col4.metric("Duration", f"{results['duration']:.1f}s")

            st.divider()

            if results["frames"]:
                st.subheader("Extracted Frames")
                cols = st.columns(min(len(results["frames"]), 5))
                for i, frame in enumerate(results["frames"]):
                    with cols[i % len(cols)]:
                        st.image(frame, caption=f"Frame {i + 1}", width="stretch")

            if len(results["frames"]) > 1:
                st.divider()
                st.subheader("Frame-to-Frame Differences")
                diffs = frame_diff_metrics(results["frames"])
                diff_text = " → ".join(f"{d:.1f}" for d in diffs)
                st.code(f"Mean pixel diff: {diff_text}", language=None)
                st.caption(
                    "Scene changes, camera movement, and lighting also cause differences — not proof of manipulation."
                )

            st.divider()
            st.subheader("Observations")
            for obs in results["observations"]:
                st.markdown(f"- {obs}")

            st.session_state.results.append(
                {
                    "filename": uploaded.name,
                    "module": "Video",
                    "sha256": "",
                    "observations": results["observations"],
                    "extra": {
                        "FPS": f"{results['fps']:.1f}",
                        "Resolution": f"{results['width']}×{results['height']}",
                        "Duration": f"{results['duration']:.1f}s",
                        "Frames": str(results["frame_count"]),
                    },
                }
            )

        except Exception as e:
            st.error(f"Error processing video: {str(e)}")

# ─── AUDIO FORENSICS ───────────────────────────────────────────
elif page == "Audio Forensics":
    home_logo()
    page_header(
        "Forensic Module",
        "Audio Forensics",
        "Upload an audio file to view its waveform and spectrogram. Optionally compare two recordings.",
    )

    uploaded = st.file_uploader(
        "Upload Audio (WAV, MP3, OGG, FLAC, M4A, AAC, etc.)",
        type=["wav", "mp3", "ogg", "flac", "m4a", "aac", "wma", "opus", "aiff", "aif"],
        key="audio_uploader",
    )

    if uploaded is not None:
        if (
            st.session_state.aud_upload_name != uploaded.name
            or st.session_state.aud_upload_bytes is None
        ):
            st.session_state.aud_upload_bytes = uploaded.read()
            st.session_state.aud_upload_name = uploaded.name
        audio_bytes = st.session_state.aud_upload_bytes
        st.divider()

        try:
            results = analyze_audio(audio_bytes, uploaded.name)

            st.subheader("Waveform")
            st.pyplot(results["waveform_fig"])

            st.subheader("Spectrogram")
            st.pyplot(results["spectrogram_fig"])

            st.caption(
                "Waveform and spectrogram patterns display signal characteristics. "
                "They **cannot** by itself establish whether a voice is AI-generated or cloned."
            )

            st.divider()
            st.subheader("Observations")
            for obs in results["observations"]:
                st.markdown(f"- {obs}")

            st.session_state.results.append(
                {
                    "filename": uploaded.name,
                    "module": "Audio",
                    "sha256": "",
                    "observations": results["observations"],
                    "extra": {
                        "Sample Rate": f"{results['sample_rate']} Hz",
                        "Duration": f"{results['duration']:.2f}s",
                    },
                }
            )

            st.divider()
            st.subheader("Compare with Another Recording")
            st.caption(
                "Upload a second audio file to compare waveforms and RMS levels."
            )

            uploaded_b = st.file_uploader(
                "Upload comparison audio (WAV)",
                type=["wav"],
                key="audio_compare_uploader",
            )

            if uploaded_b is not None:
                audio_b = uploaded_b.read()
                samples_b, rate_b = load_audio(audio_b)
                samples_a = results["samples"]

                comparison = compare_audio(
                    samples_a, results["sample_rate"], samples_b, rate_b
                )
                for obs in comparison["observations"]:
                    st.markdown(f"- {obs}")

        except Exception as e:
            st.error(f"Error processing audio: {str(e)}")

# ─── EVIDENCE REPORT ───────────────────────────────────────────
elif page == "Evidence Report":
    home_logo()
    page_header(
        "Output", "Evidence Report", "Generate a PDF report from your analysis results."
    )

    if not st.session_state.results:
        st.info(
            "No results yet. Run some analyses first from the Image, Video, or Audio modules."
        )
    else:
        st.subheader("Accumulated Results")
        for i, r in enumerate(st.session_state.results):
            with st.expander(f"{i + 1}. {r['filename']} ({r['module']})"):
                st.text(f"Module: {r['module']}")
                if r.get("sha256"):
                    st.text(f"SHA-256: {r['sha256']}")
                st.markdown("**Observations:**")
                for obs in r.get("observations", []):
                    st.markdown(f"- {obs}")

        st.divider()

        if st.button("Generate PDF Report", type="primary"):
            with st.spinner("Building PDF..."):
                pdf_bytes = generate_report(st.session_state.results)

            st.download_button(
                label="Download Report",
                data=pdf_bytes,
                file_name="TRUTHSCAN_Evidence_Report.pdf",
                mime="application/pdf",
            )
            st.success("Report generated! Click the download button above.")

        st.divider()

        if st.button("Clear Results", type="secondary"):
            st.session_state.results = []
            st.rerun()

# ─── ABOUT ─────────────────────────────────────────────────────
elif page == "About":
    home_logo()
    page_header(
        "Reference",
        "About TRUTHSCAN",
        "A digital forensics demonstration.",
    )

    # ── Project overview ────────────────────────────────────────
    st.markdown(
        """
        <div class="about-section">
            <div class="about-eyebrow">Project Overview</div>
            <h3>Built to teach, not to accuse</h3>
            <p class="about-lead">
                <strong>TRUTHSCAN</strong> is a digital forensics demonstration built by
                students at <strong>MES College of Engineering, Kuttippuram</strong> for the
                CLICK District Conclave (11 December 2026). It bundles several classic
                forensic techniques — hashing, metadata inspection, error level analysis,
                frame comparison and spectral visualization — into one workflow so anyone
                can learn <em>how</em> media is checked, not just whether it "looks fake".
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── What each module does ───────────────────────────────────
    st.markdown("### What each module does")
    modules = [
        (
            "Image Forensics",
            "Upload an image and get a <strong>SHA-256 fingerprint</strong>, a full "
            "<strong>EXIF metadata</strong> breakdown (camera, lens, software, GPS), and an "
            "<strong>Error Level Analysis</strong> heat map that highlights compression "
            "artifacts inconsistent with the rest of the frame.",
        ),
        (
            "Video Forensics",
            "Extracts representative <strong>frames</strong> from an uploaded video, reads "
            "container properties (codec, duration, bitrate), and runs a "
            "<strong>frame-to-frame comparison</strong> to flag sudden changes that may "
            "indicate splicing or generated content.",
        ),
        (
            "Audio Forensics",
            "Renders the <strong>waveform</strong> and a <strong>spectrogram</strong> of an "
            "audio clip so you can see frequency energy over time, and compares two clips to "
            "surface differences in spectral content.",
        ),
        (
            "Evidence Report",
            "Collects every observation made during the session and generates a "
            "<strong>downloadable PDF report</strong> with a timestamp, the file hash, and "
            "the findings — ready to attach to a case file.",
        ),
    ]
    for title, desc in modules:
        st.markdown(
            f"""
            <div class="about-module">
                <div class="about-module-title">{title}</div>
                <p class="about-module-desc">{desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── How it was built ────────────────────────────────────────
    st.markdown("### How it was built")
    st.markdown(
        """
        <div class="about-section">
            <ol class="about-steps">
                <li><strong>Design system first.</strong> The entire UI is driven by a
                    "Warm Paper &amp; Terracotta" theme — terracotta primary, warm paper
                    surfaces, and two typefaces (Schibsted Grotesk for headings,
                    Commissioner for body text).</li>
                <li><strong>Streamlit as the engine.</strong> Every module is a page in
                    one Streamlit app; navigation state is kept in <code>st.session_state</code>
                    so switching modules never loses your uploaded files or results.</li>
                <li><strong>Forensic math in Python.</strong> Hashing via <code>hashlib</code>,
                    metadata via <code>Pillow/EXIF</code>, image analysis via <code>OpenCV</code>
                    and <code>NumPy</code>, audio via <code>SciPy</code>, plots via
                    <code>Matplotlib</code>, and PDF output via <code>ReportLab</code>.</li>
                <li><strong>Session evidence trail.</strong> Every scan is appended to a
                    session list, so the Evidence Report can bundle all results into a
                    single timestamped PDF at the end.</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Tech stack chips ────────────────────────────────────────
    st.markdown("### Technical stack")
    chips = [
        "Python 3.11+",
        "Streamlit",
        "Pillow",
        "OpenCV",
        "SciPy",
        "NumPy",
        "Matplotlib",
        "ReportLab",
        "hashlib (SHA-256)",
    ]
    st.markdown(
        '<div class="about-chips">'
        + "".join(
            f'<span class="about-chip"><span class="about-chip-dot"></span>{c}</span>'
            for c in chips
        )
        + "</div>",
        unsafe_allow_html=True,
    )

    # ── Limitations ─────────────────────────────────────────────
    st.markdown("### Limitations — read this first")
    limits = [
        (
            "Error Level Analysis",
            "JPEG compression, re-saving, resizing and ordinary editing can all create "
            "artifacts. ELA is not a reliable standalone deepfake detector.",
        ),
        (
            "Metadata",
            "EXIF data can be missing, edited or fabricated — absence of metadata proves "
            "nothing.",
        ),
        (
            "Video",
            "Frame differences can result from movement, lighting changes or scene cuts, "
            "not manipulation.",
        ),
        (
            "Audio",
            "Spectrograms display signal characteristics, not voice authenticity.",
        ),
        ("Hashing", "SHA-256 detects file changes, not authorship or truthfulness."),
    ]
    for title, desc in limits:
        st.markdown(
            f"""
            <div class="about-limit">
                <div class="about-limit-title">⚠ {title}</div>
                <p class="about-limit-desc">{desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="about-section">
            <div class="about-eyebrow">Team</div>
            <p class="about-lead">
                Built as part of the <strong>CLICK</strong> (Community Led Initiative for
                Cyber Resilient Keralam) programme.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption("See it. Scan it. Verify it.")

# ─── Footer ────────────────────────────────────────────────────
st.divider()
st.caption(
    "Educational deepfake screening demonstration. "
    "Results in session: " + str(len(st.session_state.results))
)
