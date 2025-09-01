#!/usr/bin/env python3
"""
Setup script for YouTube Downloader project
Creates virtual environment, installs dependencies, and sets up ffmpeg
"""

import os
import sys
import subprocess
import platform
import urllib.request
import zipfile
import shutil
from pathlib import Path

def run_command(cmd, check=True, shell=False):
    """Run a command and return the result"""
    print(f"Running: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    try:
        result = subprocess.run(cmd, check=check, shell=shell, 
                              capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        return result
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {e}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        if check:
            sys.exit(1)
        return e

def create_venv():
    """Create virtual environment"""
    print("\n=== Creating virtual environment ===")
    
    venv_path = Path("venv")
    if venv_path.exists():
        print("Virtual environment already exists. Removing...")
        shutil.rmtree(venv_path)
    
    run_command([sys.executable, "-m", "venv", "venv"])
    print("Virtual environment created successfully")

def get_venv_python():
    """Get the path to Python in the virtual environment"""
    if platform.system() == "Windows":
        return Path("venv/Scripts/python.exe")
    else:
        return Path("venv/bin/python")

def get_venv_pip():
    """Get the path to pip in the virtual environment"""
    if platform.system() == "Windows":
        return Path("venv/Scripts/pip.exe")
    else:
        return Path("venv/bin/pip")

def install_python_packages():
    """Install required Python packages"""
    print("\n=== Installing Python packages ===")
    
    pip_path = get_venv_pip()
    
    # Upgrade pip first
    run_command([str(pip_path), "install", "--upgrade", "pip"])
    
    # Install required packages
    packages = [
        "yt-dlp",
        "requests"
    ]
    
    for package in packages:
        print(f"Installing {package}...")
        run_command([str(pip_path), "install", package])
    
    print("Python packages installed successfully")

def download_ffmpeg_windows():
    """Download and install ffmpeg on Windows"""
    print("\n=== Installing ffmpeg (Windows) ===")
    
    ffmpeg_dir = Path("venv/ffmpeg")
    ffmpeg_exe = ffmpeg_dir / "bin" / "ffmpeg.exe"
    
    if ffmpeg_exe.exists():
        print("ffmpeg already exists in venv")
        return
    
    # Download ffmpeg
    ffmpeg_url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    zip_path = Path("ffmpeg.zip")
    
    print("Downloading ffmpeg (this may take a while)...")
    try:
        # Show progress during download
        def show_progress(block_num, block_size, total_size):
            if total_size > 0:
                percent = min(100, (block_num * block_size * 100) // total_size)
                print(f"\rProgress: {percent}%", end="", flush=True)
        
        urllib.request.urlretrieve(ffmpeg_url, zip_path, show_progress)
        print("\nffmpeg downloaded")
    except Exception as e:
        print(f"\nFailed to download ffmpeg: {e}")
        print("Please install ffmpeg manually from https://ffmpeg.org/")
        return
    
    # Extract ffmpeg
    print("Extracting ffmpeg...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall("temp_ffmpeg")
        
        # Find the extracted folder (name varies)
        temp_dir = Path("temp_ffmpeg")
        extracted_dirs = [d for d in temp_dir.iterdir() if d.is_dir()]
        if extracted_dirs:
            extracted_dir = extracted_dirs[0]
            
            # Move to venv directory
            if ffmpeg_dir.exists():
                shutil.rmtree(ffmpeg_dir)
            shutil.move(str(extracted_dir), str(ffmpeg_dir))
            
            # Verify installation
            if ffmpeg_exe.exists():
                print(" ffmpeg installed successfully")
                print(f"   Location: {ffmpeg_exe}")
            else:
                print("ERROR: ffmpeg installation verification failed")
        else:
            print("ERROR: No extracted directory found")
        
        # Cleanup
        shutil.rmtree(temp_dir)
        zip_path.unlink()
        
    except Exception as e:
        print(f"ERROR: Failed to extract ffmpeg: {e}")
        print("Please install ffmpeg manually from https://ffmpeg.org/")

def install_ffmpeg_unix():
    """Install ffmpeg on Unix-like systems"""
    print("\n=== Installing ffmpeg (Unix/Linux/macOS) ===")
    
    system = platform.system().lower()
    
    if system == "darwin":  # macOS
        print("Attempting to install ffmpeg via Homebrew...")
        result = run_command(["brew", "--version"], check=False)
        if result.returncode == 0:
            run_command(["brew", "install", "ffmpeg"])
        else:
            print("Homebrew not found. Please install ffmpeg manually:")
            print("  brew install ffmpeg  (with Homebrew)")
            print("  or download from https://ffmpeg.org/")
    
    elif system == "linux":
        print("Please install ffmpeg using your system package manager:")
        print("  Ubuntu/Debian: sudo apt install ffmpeg")
        print("  CentOS/RHEL: sudo yum install ffmpeg")
        print("  Fedora: sudo dnf install ffmpeg")
        print("  Arch: sudo pacman -S ffmpeg")

def install_ffmpeg():
    """Install ffmpeg based on the operating system"""
    if platform.system() == "Windows":
        download_ffmpeg_windows()
    else:
        install_ffmpeg_unix()

def create_requirements_txt():
    """Create requirements.txt file"""
    print("\n=== Creating requirements.txt ===")
    
    requirements = [
        "yt-dlp>=2023.7.6",
        "requests>=2.31.0"
    ]
    
    with open("requirements.txt", "w") as f:
        f.write("\n".join(requirements) + "\n")
    
    print(" requirements.txt created")

def test_installation():
    """Test if everything is installed correctly"""
    print("\n=== Testing installation ===")
    
    python_path = get_venv_python()
    
    # Test yt-dlp
    print("Testing yt-dlp...")
    result = run_command([str(python_path), "-m", "yt_dlp", "--version"], check=False)
    if result.returncode == 0:
        print(" yt-dlp is working")
    else:
        print("ERROR: yt-dlp test failed")
    
    # Test ffmpeg
    print("Testing ffmpeg...")
    if platform.system() == "Windows":
        ffmpeg_path = Path("venv/ffmpeg/bin/ffmpeg.exe")
        if ffmpeg_path.exists():
            result = run_command([str(ffmpeg_path), "-version"], check=False)
            if result.returncode == 0:
                print(" ffmpeg is working")
            else:
                print("ERROR: ffmpeg test failed")
        else:
            print("ERROR: ffmpeg not found in venv")
    else:
        result = run_command(["ffmpeg", "-version"], check=False, shell=True)
        if result.returncode == 0:
            print(" ffmpeg is working")
        else:
            print("ERROR: ffmpeg test failed - please install manually")

def main():
    """Main setup function"""
    print("YouTube Downloader Setup Script")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("ERROR: Python 3.7 or higher is required")
        sys.exit(1)
    
    print(f" Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    try:
        create_venv()
        install_python_packages()
        install_ffmpeg()
        create_requirements_txt()
        test_installation()
        
        print("\n" + "=" * 50)
        print("Setup completed successfully!")
        print("\nTo activate the virtual environment:")
        
        if platform.system() == "Windows":
            print("  venv\\Scripts\\activate")
        else:
            print("  source venv/bin/activate")
        
        print("\nTo run the YouTube downloader:")
        print("  python youtube_downloader.py")
        
    except KeyboardInterrupt:
        print("\nERROR: Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nERROR: Setup failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()