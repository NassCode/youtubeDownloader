# YouTube Video Downloader

A Python-based YouTube video downloader using yt-dlp with automatic quality selection, custom output directories, and integrated ffmpeg support.

## Features

- Download YouTube videos in various quality options (1080p, 720p, 480p, or best available)
- Interactive quality selection with format preview
- Custom output directory support
- Integrated ffmpeg for video/audio merging
- Automatic virtual environment setup
- Cross-platform support (Windows, Linux, macOS)
- Command-line interface with argument support
- Progress tracking and error handling

## Quick Start

### Windows
```bash
# Clone or download the repository
git clone <repository-url>
cd pyscripts

# Run the setup script
setup.bat
# or
python setup.py

# Activate virtual environment
venv\Scripts\activate

# Run the downloader
python youtube_downloader.py
```

### Linux/macOS
```bash
# Clone or download the repository
git clone <repository-url>
cd pyscripts

# Make setup script executable and run
chmod +x setup.sh
./setup.sh
# or
python3 setup.py

# Activate virtual environment
source venv/bin/activate

# Run the downloader
python youtube_downloader.py
```

## Setup

The setup process automatically:
1. Creates a Python virtual environment
2. Installs required dependencies (`yt-dlp`, `requests`)
3. Downloads and configures ffmpeg (Windows) or provides installation instructions (Linux/macOS)
4. Creates a `requirements.txt` file
5. Tests the installation

### Manual Setup

If you prefer manual setup:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install yt-dlp requests

# Install ffmpeg manually if needed
# Windows: Download from https://ffmpeg.org/
# Linux: sudo apt install ffmpeg (Ubuntu/Debian)
# macOS: brew install ffmpeg
```

## Usage

### Interactive Mode
```bash
python youtube_downloader.py
```
- Enter the YouTube URL when prompted
- Select quality option (1-4)
- Choose output directory (or use default `downloads/`)

### Command Line Mode
```bash
# Basic usage
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"

# With quality selection
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --quality 1080p

# With custom output directory
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --output my_videos

# Combined options
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -q 720p -o downloads/music
```

### Quality Options
- `1` or `best` - Best quality available
- `2` or `1080p` - 1080p resolution
- `3` or `720p` - 720p resolution  
- `4` or `480p` - 480p resolution

## Project Structure

```
pyscripts/
├── youtube_downloader.py  # Main downloader script
├── setup.py              # Cross-platform setup script
├── setup.bat              # Windows setup script
├── setup.sh               # Unix/Linux/macOS setup script
├── requirements.txt       # Python dependencies
├── venv/                  # Virtual environment (created by setup)
├── downloads/             # Default download directory
└── README.md              # This file
```

## Dependencies

- **Python 3.7+** - Required
- **yt-dlp** - YouTube video downloading
- **requests** - HTTP requests handling
- **ffmpeg** - Video/audio processing and merging

## Troubleshooting

### Common Issues

**ffmpeg not found:**
- Windows: The setup script should automatically download ffmpeg
- Linux/macOS: Install ffmpeg using your package manager
- Verify ffmpeg is in your PATH or located in `venv/ffmpeg/bin/`

**Download fails:**
- Update yt-dlp: `venv/Scripts/pip install --upgrade yt-dlp`
- Check if the video is available in your region
- Try a different quality option

**Virtual environment issues:**
- Delete the `venv` folder and run setup again
- Ensure you have sufficient permissions to create directories

### Manual ffmpeg Installation

**Windows:**
1. Download from https://www.gyan.dev/ffmpeg/builds/
2. Extract to `venv/ffmpeg/`
3. Ensure `ffmpeg.exe` is in `venv/ffmpeg/bin/`

**Linux:**
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install ffmpeg

# CentOS/RHEL
sudo yum install ffmpeg

# Fedora
sudo dnf install ffmpeg
```

**macOS:**
```bash
# Using Homebrew
brew install ffmpeg

# Using MacPorts
sudo port install ffmpeg
```

## Command Line Arguments

```
usage: youtube_downloader.py [-h] [-q QUALITY] [-o OUTPUT] [url]

YouTube Video Downloader using yt-dlp

positional arguments:
  url                   YouTube video URL

optional arguments:
  -h, --help            show this help message and exit
  -q QUALITY, --quality QUALITY
                        Quality selection (e.g., '720p', '1080p', 'best', 'worst')
  -o OUTPUT, --output OUTPUT
                        Output directory (default: downloads)
```

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## Disclaimer

This tool is for educational and personal use only. Please respect YouTube's Terms of Service and copyright laws. Only download content you have permission to download.