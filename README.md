# TRUTHSCAN — Digital Forensics Demonstration

TRUTHSCAN is a web-based digital forensics toolkit for examining media files. It provides modules for image, video, and audio analysis, plus an evidence report generator that bundles all results into a PDF.

Built by students at **MES College of Engineering, Kuttippuram** for the CLICK District Conclave (11 December 2026).

---

## Features

- **Image Forensics** — SHA-256 hashing, EXIF metadata extraction, Error Level Analysis (ELA), and channel statistics
- **Video Forensics** — Frame extraction, inter-frame difference metrics, and visual inspection
- **Audio Forensics** — Waveform visualization, spectrogram analysis, and signal characteristics
- **Evidence Report** — Bundle all scan results into a timestamped PDF export

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Image Processing | Pillow, OpenCV |
| Audio Processing | SciPy, Matplotlib |
| Numerical Computing | NumPy |
| PDF Generation | ReportLab |
| Theme | Warm Paper & Terracotta design system |

---

## Quick Start

### Prerequisites

- **Python 3.9+** (Python 3.14 recommended)
- **pip** (Python package installer)

### Installation

#### Linux / macOS

```bash
# Clone the repository
git clone https://github.com/mihrajmashoor8301-collab/TRUTHSCAN.git
cd TRUTHSCAN

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

#### Windows

1. **Install Python** from [python.org](https://www.python.org/downloads/)
   - Check "Add Python to PATH" during installation
   - Version 3.9+ is required

2. **Open Command Prompt or PowerShell**

3. **Clone and setup:**
```powershell
# Clone the repository
git clone https://github.com/mihrajmashoor8301-collab/TRUTHSCAN.git
cd TRUTHSCAN

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

4. **Browser opens automatically** at `http://localhost:8501`

   If it doesn't open, manually visit: `http://localhost:8501`

---

## Detailed Deployment Instructions

### Linux (Ubuntu/Debian)

```bash
# Update package list
sudo apt update

# Install Python and pip if not present
sudo apt install python3 python3-pip python3-venv

# Clone repository
git clone https://github.com/mihrajmashoor8301-collab/TRUTHSCAN.git
cd TRUTHSCAN

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
streamlit run app.py
```

### macOS

```bash
# Install Homebrew if not present
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python

# Clone and setup
git clone https://github.com/mihrajmashoor8301-collab/TRUTHSCAN.git
cd TRUTHSCAN

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

### Windows (Detailed)

#### Method 1: Using Python Installer

1. Download Python from [python.org](https://www.python.org/downloads/windows/)
2. Run the installer — **check "Add Python 3.x to PATH"**
3. Click "Install Now"

#### Method 2: Using Microsoft Store

1. Open Microsoft Store
2. Search for "Python 3.12" or "Python 3.11"
3. Install

#### After Python Installation

```powershell
# Open PowerShell or Command Prompt

# Verify Python
python --version

# Verify pip
pip --version

# Clone repository
git clone https://github.com/mihrajmashoor8301-collab/TRUTHSCAN.git
cd TRUTHSCAN

# Create virtual environment
python -m venv venv

# Activate (PowerShell)
.\venv\Scripts\Activate.ps1

# Activate (Command Prompt)
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Run
streamlit run app.py
```

**Troubleshooting Windows:**

- If `python` command not found: Reinstall Python with "Add to PATH" checked
- If `Activate.ps1` is blocked: Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- If `git` command not found: Install [Git for Windows](https://gitforwindows.org/)

---

## Configuration

### Streamlit Configuration

The app uses `.streamlit/config.toml` for theme and server settings:

```toml
[theme]
base = "light"
primaryColor = "#5E8B7E"
backgroundColor = "#EFF3F1"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#22333B"

[browser]
gatherUsageStats = false

[server]
headless = true
```

### Custom Port

To run on a different port:

```bash
streamlit run app.py --server.port 8502
```

### Headless Mode (for servers)

```bash
streamlit run app.py --server.headless true
```

---

## Sample Data

The repository includes sample media files for testing:

```
samples/
├── images/
│   ├── sample_image.jpg
│   └── sample_image_2.jpg
├── videos/
│   └── sample_video.mp4
└── audio/
    ├── sample_audio_genuine.wav
    └── sample_audio_synthetic.wav
```

You can upload your own files or use these samples to test the forensics modules.

---

## Project Structure

```
TRUTHSCAN/
├── app.py                 # Main Streamlit application
├── theme.py               # Custom theme and UI components
├── requirements.txt       # Python dependencies
├── modules/
│   ├── __init__.py
│   ├── image_forensics.py # Image analysis module
│   ├── video_forensics.py # Video analysis module
│   ├── audio_forensics.py # Audio analysis module
│   └── evidence_report.py # PDF report generation
├── assets/
│   ├── logo.svg           # Main logo
│   ├── logo-mark.svg      # Logo mark
│   └── icon_*.svg         # Module icons
├── samples/               # Sample media files
└── .streamlit/
    └── config.toml        # Streamlit configuration
```

---

## Usage

1. **Launch the app** using the deployment instructions above
2. **Navigate** using the sidebar menu
3. **Upload media files** (images, videos, audio)
4. **Analyze** using the forensic modules
5. **Generate reports** from the Evidence Report section

### Modules

| Module | Description |
|--------|-------------|
| Image Forensics | Hash, metadata, ELA analysis |
| Video Forensics | Frame extraction, diff metrics |
| Audio Forensics | Waveform, spectrogram |
| Evidence Report | PDF export of all results |

---

## Troubleshooting

### Common Issues

**"streamlit: command not found"**
- Ensure virtual environment is activated
- Try: `python -m streamlit run app.py`

**"ModuleNotFoundError"**
- Reinstall dependencies: `pip install -r requirements.txt --upgrade`

**Port already in use**
- Use a different port: `streamlit run app.py --server.port 8502`

**Blank page in browser**
- Hard refresh: Ctrl+Shift+R (Windows/Linux) or Cmd+Shift+R (macOS)
- Clear browser cache

**OpenCV import error**
- On Linux: `sudo apt install libgl1-mesa-glx libglib2.0-0`
- On Windows: Usually works out of the box

---

## Development

### Running in Development Mode

```bash
# Activate virtual environment
source venv/bin/activate  # Linux/macOS
.\venv\Scripts\activate   # Windows

# Run with auto-reload
streamlit run app.py
```

### Adding New Modules

1. Create a new file in `modules/`
2. Import it in `app.py`
3. Add navigation in `theme.py` sidebar

---

## Limitations

- This is a **demonstration tool** for educational purposes
- Forensic analysis results are **indicative, not conclusive**
- Not a substitute for professional forensic investigation
- Audio/video analysis cannot definitively detect AI-generated content

---

## License

MIT License — see LICENSE file for details.

---

## Credits

**Built by:** MES College of Engineering, Kuttippuram  
**Event:** CLICK District Conclave, 11 December 2026  
**Tagline:** See it. Scan it. Verify it.

---

## Support

For issues or questions:
- Open an [Issue](https://github.com/mihrajmashoor8301-collab/TRUTHSCAN/issues)
- Check existing issues for solutions

---

**Version:** 1.0.0  
**Last Updated:** December 2026