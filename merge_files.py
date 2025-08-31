import os
import subprocess
import argparse
import glob

def get_ytdlp_path():
    """Get the path to yt-dlp executable"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ytdlp_path = os.path.join(script_dir, 'venv', 'Scripts', 'yt-dlp.exe')
    
    if os.path.exists(ytdlp_path):
        return ytdlp_path
    else:
        return 'yt-dlp'

def find_separate_files(directory):
    """Find video and audio files that need merging"""
    video_files = []
    audio_files = []
    
    for file in os.listdir(directory):
        if file.endswith('.f399.mp4') or file.endswith('.f298.mp4') or file.endswith('.f136.mp4'):
            # High quality video files
            video_files.append(file)
        elif file.endswith('.f140.m4a') or file.endswith('.f251.webm'):
            # Audio files
            audio_files.append(file)
    
    pairs = []
    for video in video_files:
        base_name = video.rsplit('.f', 1)[0]  # Remove format extension
        for audio in audio_files:
            if audio.startswith(base_name):
                pairs.append((video, audio, base_name))
                break
    
    return pairs

def merge_with_ytdlp(video_path, audio_path, output_path):
    """Use yt-dlp's post-processor to merge files"""
    try:
        ytdlp_path = get_ytdlp_path()
        
        # Create a temporary concat file
        temp_dir = os.path.dirname(video_path)
        temp_file = os.path.join(temp_dir, 'temp_merge.txt')
        
        with open(temp_file, 'w') as f:
            f.write(f"file '{os.path.abspath(video_path)}'\n")
        
        # Use ffmpeg directly if available, or try alternative
        cmd = [
            'ffmpeg',
            '-i', video_path,
            '-i', audio_path,
            '-c:v', 'copy',
            '-c:a', 'aac',
            '-strict', 'experimental',
            output_path
        ]
        
        print(f"Merging: {video_path} + {audio_path} -> {output_path}")
        result = subprocess.run(cmd, capture_output=True)
        
        if os.path.exists(temp_file):
            os.remove(temp_file)
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"Error merging files: {e}")
        return False

def simple_download_merged(url, output_dir="downloads"):
    """Download and auto-merge using yt-dlp"""
    try:
        ytdlp_path = get_ytdlp_path()
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        cmd = [
            ytdlp_path,
            '-f', 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
            '--merge-output-format', 'mp4',
            '-o', os.path.join(output_dir, '%(title)s.%(ext)s'),
            url
        ]
        
        print("Downloading with auto-merge...")
        print(f"Command: {' '.join(cmd)}")
        
        result = subprocess.run(cmd)
        return result.returncode == 0
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Merge separate video/audio files or download merged")
    parser.add_argument("-d", "--directory", default="downloads", help="Directory containing files to merge")
    parser.add_argument("-u", "--url", help="YouTube URL to download merged")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory")
    
    args = parser.parse_args()
    
    if args.url:
        # Download with auto-merge
        success = simple_download_merged(args.url, args.output)
        if success:
            print("Download and merge completed!")
        else:
            print("Failed to download/merge")
    else:
        # Merge existing files
        pairs = find_separate_files(args.directory)
        
        if not pairs:
            print(f"No separate video/audio files found in {args.directory}")
            print("Looking for files like: *.f399.mp4, *.f140.m4a")
            return
        
        print(f"Found {len(pairs)} file pairs to merge:")
        
        for video, audio, base_name in pairs:
            video_path = os.path.join(args.directory, video)
            audio_path = os.path.join(args.directory, audio)
            output_path = os.path.join(args.directory, f"{base_name}.mp4")
            
            print(f"\nMerging: {base_name}")
            success = merge_with_ytdlp(video_path, audio_path, output_path)
            
            if success:
                print(f"✓ Successfully merged: {output_path}")
                # Optionally remove separate files
                response = input("Delete separate files? (y/N): ")
                if response.lower() == 'y':
                    os.remove(video_path)
                    os.remove(audio_path)
                    print("Separate files deleted")
            else:
                print(f"✗ Failed to merge: {base_name}")

if __name__ == "__main__":
    main()