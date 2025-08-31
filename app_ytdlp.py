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
        return 'yt-dlp'  # fallback to system yt-dlp

def get_video_info(url):
    """Get video information using yt-dlp"""
    try:
        ytdlp_path = get_ytdlp_path()
        
        cmd = [
            ytdlp_path,
            '--dump-json',
            '--no-download',
            url
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"Error getting video info: {result.stderr}")
            return None
        
        # Parse video info
        video_info = json.loads(result.stdout.strip())
        return video_info
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def show_formats(url):
    """Show available formats"""
    try:
        ytdlp_path = get_ytdlp_path()
        
        cmd = [
            ytdlp_path,
            '--list-formats',
            url
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            return result.stdout
        else:
            print(f"Error getting formats: {result.stderr}")
            return None
            
    except Exception as e:
        print(f"Error: {e}")
        return None

def download_video(url, output_path="downloads", quality_choice=None):
    """Download video using yt-dlp"""
    try:
        print("Fetching video information...")
        
        # Get video info
        video_info = get_video_info(url)
        
        if not video_info:
            print("Error: Could not fetch video information")
            return False
        
        print(f"Title: {video_info.get('title', 'Unknown')}")
        print(f"Channel: {video_info.get('uploader', 'Unknown')}")
        
        duration = video_info.get('duration', 0)
        if duration:
            print(f"Duration: {duration // 60}:{duration % 60:02d}")
        
        # Create output directory
        if not os.path.exists(output_path):
            os.makedirs(output_path)
            print(f"Created directory: {output_path}")
        
        ytdlp_path = get_ytdlp_path()
        
        # Build yt-dlp command
        cmd = [
            ytdlp_path,
            '-o', os.path.join(output_path, '%(title)s.%(ext)s'),
            '--merge-output-format', 'mp4',  # Force merge to MP4
            url
        ]
        
        # Handle quality selection
        if quality_choice:
            if quality_choice == "best":
                # Get best video+audio combination
                cmd.extend(['-f', 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best'])
            elif quality_choice == "worst":
                cmd.extend(['-f', 'worst'])
            elif quality_choice == "1080p":
                # Try merged first, fallback to best available
                cmd.extend(['-f', 'best[height<=1080][ext=mp4]/bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080]'])
            elif quality_choice == "720p":
                # Try merged first, fallback to best available
                cmd.extend(['-f', 'best[height<=720][ext=mp4]/bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720]'])
            elif quality_choice == "480p":
                # Try merged first, fallback to best available
                cmd.extend(['-f', 'best[height<=480][ext=mp4]/bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480]'])
            else:
                # Try specific resolution with best audio
                resolution_num = quality_choice.replace('p', '')
                cmd.extend(['-f', f'bestvideo[height<={resolution_num}][ext=mp4]+bestaudio[ext=m4a]/best[height<={resolution_num}]'])
        else:
            # Interactive mode - show formats first
            formats_output = show_formats(url)
            if formats_output:
                print("\nAvailable formats:")
                print("-" * 80)
                print(formats_output)
                print("-" * 80)
                
                format_choice = input("\nEnter format ID (or press Enter for best quality): ").strip()
                if format_choice:
                    cmd.extend(['-f', format_choice])
                else:
                    cmd.extend(['-f', 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best'])
            else:
                cmd.extend(['-f', 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best'])
        
        print("Downloading...")
        print(f"Debug - yt-dlp path: {ytdlp_path}")
        print(f"Debug - Command: {' '.join(cmd)}")
        
        # Add FFmpeg to PATH for this process
        env = os.environ.copy()
        script_dir = os.path.dirname(os.path.abspath(__file__))
        ffmpeg_dir = os.path.join(script_dir, 'venv', 'Scripts')
        env['PATH'] = ffmpeg_dir + os.pathsep + env['PATH']
        
        # Execute download with updated environment
        result = subprocess.run(cmd, env=env)
        
        if result.returncode == 0:
            print("Download completed!")
            print(f"Saved to: {output_path}")
            return True
        else:
            print("Download failed!")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="YouTube Video Downloader using yt-dlp")
    parser.add_argument("url", nargs="?", help="YouTube video URL")
    parser.add_argument("-q", "--quality", help="Quality selection (e.g., '720p', '1080p', 'best', 'worst')")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory (default: downloads)")
    
    args = parser.parse_args()
    
    # Get URL from command line or prompt user
    if args.url:
        video_url = args.url
    else:
        video_url = input("Enter YouTube video URL: ")
    
    if not video_url.strip():
        print("No URL provided!")
        return
    
    success = download_video(video_url, args.output, args.quality)
    if not success:
        print("\nIf this continues to fail, try updating yt-dlp:")
        print("   venv/Scripts/pip install --upgrade yt-dlp")

if __name__ == "__main__":
    main()