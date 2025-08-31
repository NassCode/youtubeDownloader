import os
import argparse
from pytube import YouTube
import ssl
import certifi

def get_available_streams(yt):
    """Get available video streams with quality information"""
    streams = []
    
    # Get progressive streams (video + audio)
    progressive_streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()
    for stream in progressive_streams:
        streams.append({
            'itag': stream.itag,
            'resolution': stream.resolution,
            'fps': stream.fps,
            'filesize': stream.filesize_mb,
            'type': 'Progressive (MP4)',
            'stream': stream
        })
    
    # Get adaptive video streams
    video_streams = yt.streams.filter(adaptive=True, only_video=True, file_extension='mp4').order_by('resolution').desc()
    for stream in video_streams:
        streams.append({
            'itag': stream.itag,
            'resolution': stream.resolution,
            'fps': stream.fps,
            'filesize': stream.filesize_mb,
            'type': 'Video Only (MP4)',
            'stream': stream
        })
    
    return streams

def display_streams(streams):
    """Display available streams in a formatted table"""
    print("\n📋 Available Quality Options:")
    print("-" * 80)
    print(f"{'#':<3} {'Quality':<10} {'FPS':<5} {'Size (MB)':<12} {'Type':<20}")
    print("-" * 80)
    
    for i, stream_info in enumerate(streams, 1):
        size = f"{stream_info['filesize']:.1f}" if stream_info['filesize'] else "Unknown"
        fps = stream_info['fps'] or "N/A"
        print(f"{i:<3} {stream_info['resolution']:<10} {fps:<5} {size:<12} {stream_info['type']:<20}")
    
    print("-" * 80)

def download_youtube_video(url, output_path="downloads", quality_choice=None):
    try:
        print("🔍 Fetching video information...")
        
        # Create SSL context to handle certificate issues
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        
        # Create YouTube object with additional parameters to handle common issues
        yt = YouTube(url, use_oauth=False, allow_oauth_cache=False)
        print(f"📹 Title: {yt.title}")
        print(f"👤 Channel: {yt.author}")
        print(f"⏱️  Duration: {yt.length // 60}:{yt.length % 60:02d}")
        
        # Create output directory if it doesn't exist
        if not os.path.exists(output_path):
            os.makedirs(output_path)
            print(f"📁 Created directory: {output_path}")
        
        # Get available streams
        streams = get_available_streams(yt)
        
        if not streams:
            print("❌ No downloadable streams found!")
            return
        
        # If quality choice is provided via CLI, use it
        if quality_choice:
            if quality_choice == "best":
                selected_stream = streams[0]['stream']
                print(f"🎯 Selected best quality: {streams[0]['resolution']}")
            elif quality_choice == "worst":
                selected_stream = streams[-1]['stream']
                print(f"🎯 Selected lowest quality: {streams[-1]['resolution']}")
            else:
                # Try to find matching resolution
                matching_streams = [s for s in streams if s['resolution'] == quality_choice]
                if matching_streams:
                    selected_stream = matching_streams[0]['stream']
                    print(f"🎯 Selected quality: {quality_choice}")
                else:
                    print(f"❌ Quality '{quality_choice}' not available. Using best quality.")
                    selected_stream = streams[0]['stream']
        else:
            # Interactive mode
            display_streams(streams)
            
            while True:
                try:
                    choice = input("\n🎯 Select quality (enter number): ").strip()
                    choice_idx = int(choice) - 1
                    
                    if 0 <= choice_idx < len(streams):
                        selected_stream = streams[choice_idx]['stream']
                        print(f"✅ Selected: {streams[choice_idx]['resolution']} - {streams[choice_idx]['type']}")
                        break
                    else:
                        print(f"❌ Please enter a number between 1 and {len(streams)}")
                except ValueError:
                    print("❌ Please enter a valid number")
                except KeyboardInterrupt:
                    print("\n❌ Download cancelled by user")
                    return
        
        print("⬇️ Downloading...")
        selected_stream.download(output_path)
        
        print("✅ Download completed!")
        print(f"📁 Saved to: {output_path}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="YouTube Video Downloader with Quality Selection")
    parser.add_argument("url", nargs="?", help="YouTube video URL")
    parser.add_argument("-q", "--quality", help="Quality selection (e.g., '720p', '1080p', 'best', 'worst')")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory (default: downloads)")
    
    args = parser.parse_args()
    
    # Get URL from command line or prompt user
    if args.url:
        video_url = args.url
    else:
        video_url = input("🔗 Enter YouTube video URL: ")
    
    if not video_url.strip():
        print("❌ No URL provided!")
        return
    
    download_youtube_video(video_url, args.output, args.quality)

if __name__ == "__main__":
    main()

