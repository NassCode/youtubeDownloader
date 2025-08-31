import os
import argparse
import json
import subprocess
import sys

def get_ytdlp_path():
    """Get the path to yt-dlp executable"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ytdlp_path = os.path.join(script_dir, 'venv', 'Scripts', 'yt-dlp.exe')
    
    if os.path.exists(ytdlp_path):
        return ytdlp_path
    else:
        return 'yt-dlp'

def get_detailed_formats(url):
    """Get detailed format information"""
    try:
        ytdlp_path = get_ytdlp_path()
        
        # Get video info first
        cmd_info = [
            ytdlp_path,
            '--dump-json',
            '--no-download',
            url
        ]
        
        info_result = subprocess.run(cmd_info, capture_output=True, text=True)
        
        if info_result.returncode != 0:
            print(f"Error getting video info: {info_result.stderr}")
            return None, None
        
        video_info = json.loads(info_result.stdout.strip())
        
        # Get human-readable format list
        cmd_readable = [
            ytdlp_path,
            '--list-formats',
            url
        ]
        
        readable_result = subprocess.run(cmd_readable, capture_output=True, text=True)
        
        return video_info, readable_result.stdout
        
    except Exception as e:
        print(f"Error: {e}")
        return None, None

def download_with_format(url, format_spec, output_path="downloads"):
    """Download with specific format"""
    try:
        ytdlp_path = get_ytdlp_path()
        
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        
        cmd = [
            ytdlp_path,
            '-f', format_spec,
            '-o', os.path.join(output_path, '%(title)s.%(ext)s'),
            url
        ]
        
        print(f"Downloading with format: {format_spec}")
        print(f"Command: {' '.join(cmd)}")
        
        result = subprocess.run(cmd)
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="YouTube Quality Checker and Downloader")
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument("-f", "--format", help="Format specification (e.g., 'best', '137+140', '720p')")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory")
    
    args = parser.parse_args()
    
    print("Fetching format information...")
    video_info, formats_list = get_detailed_formats(args.url)
    
    if not video_info:
        print("Failed to get video information")
        return
    
    print(f"Title: {video_info.get('title', 'Unknown')}")
    print(f"Channel: {video_info.get('uploader', 'Unknown')}")
    
    duration = video_info.get('duration', 0)
    if duration:
        print(f"Duration: {duration // 60}:{duration % 60:02d}")
    
    print("\nAvailable formats:")
    print("=" * 100)
    print(formats_list)
    print("=" * 100)
    
    if args.format:
        format_spec = args.format
        if format_spec == "best":
            format_spec = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        elif format_spec == "720p":
            format_spec = "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best[height<=720]"
        elif format_spec == "1080p":
            format_spec = "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best[height<=1080]"
    else:
        print("\nRecommended format choices:")
        print("1. bestvideo[ext=mp4]+bestaudio[ext=m4a] - Best quality MP4 video + audio")
        print("2. best[height<=1080][ext=mp4] - Best 1080p or lower MP4")
        print("3. best[height<=720][ext=mp4] - Best 720p or lower MP4")
        print("4. Specific format ID from the list above")
        
        format_spec = input("\nEnter format specification: ").strip()
        if not format_spec:
            format_spec = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
    
    success = download_with_format(args.url, format_spec, args.output)
    
    if success:
        print("Download completed successfully!")
    else:
        print("Download failed!")

if __name__ == "__main__":
    main()