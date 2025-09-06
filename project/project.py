# Install ffmpeg and yt-dlp on your preferred platform.
# yt-dlp uses ffmpeg to download videos above 720p because YouTube streams video and audio separately at higher qualities.
# ffmpeg is used here to merge the video and audio streams.
# This script downloads the video in the best available quality and saves it to the specified directory/but without ffmpeg it will download possible quality that supported.
# It displays the download progress and the final saved location.

import yt_dlp
import os, sys


file_path = os.getcwd() + os.sep

def print_project_info():
    project_title = "Youtube Video Downloader"
    your_name = "Lalit Kumar"
    github_username = ""
    edx_username = ""
    city_country = ""
    recorded_date = ""  # e.g., 2025-08-10

    print(f"\nProject Title: {project_title}\n")
    print(f"\nName: {your_name}\n")
    print(f"\nGitHub Username: {github_username}\n")
    print(f"\nedX Username: {edx_username}\n")
    print(f"\nLocation: {city_country}\n")
    print(f"\nDate Recorded: {recorded_date}\n\n")


# Clear terminal screen.
def clear_screen():
    # 'nt' mean New Technology, the core of Windows OS
    # 'posix' mean Unix-like system
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')



def download_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        speed = d.get('_speed_str', 'N/A').strip()
        eta = d.get('_eta_str', 'N/A').strip()
        print(f"Downloading... {percent} | Speed: {speed} | ETA: {eta}", end='\r')

    elif d['status'] == 'finished':
        print("\nDownload finished, finalizing...")


def video(choice = '1'):
    quality = {
        '1': 'bestvideo[height<=480]+bestaudio/best',
        '2': 'bestvideo[height<=720]+bestaudio/best',
        '3': 'bestvideo[height<=1080]+bestaudio/best',
        '4': 'bestvideo[height<=2160]+bestaudio/best',
    }

    while True:
        print("Select video quality:")

        print("1. 480p\n2. 720p\n3. 1080p\n4. 4K\nQ. Quit")

        if choice == 'q':
            print("Exiting...")
            sys.exit(0)

        if choice in quality:
            return quality[choice]
        else:
            clear_screen()
            print("Invalid input, please try again.\n")
            return("Invalid input")


def list_formats(url):
    """List available formats for the given URL."""
    print("\nAvailable formats:\n")
    try:
        with yt_dlp.YoutubeDL({'listformats': True}) as ydl:
            ydl.extract_info(url, download=False)
    except Exception as e:
        print(f"Could not list formats: {e}")


def downloader(url, quality):
    ydl_opts = {
        'format': quality,
        # File path and name the file to save in on that path.
        'outtmpl': f'{file_path}%(title)s.%(ext)s',  # Save with video title in the specified directory
        'progress_hooks': [download_hook],  # Show progress updates
        'extractor_args': {
            'youtube': {
                'player-client': ['ios']  # Avoid SABR issues
            }
        }

    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            # Extract video information
            info_dict = ydl.extract_info(url, download=False)

            if info_dict:
                print(f"Title: {info_dict.get('title', 'N/A')}")
                print("Downloading...")
                ydl.download([url])
                print(f"Download completed! Saved to: {file_path}")
                return f"Download completed! Saved to: {file_path}"
            else:
                print("Failed to retrieve video info. Exiting.")
                sys.exit(0)

    except yt_dlp.utils.DownloadError as e:
        if "Requested format is not available" in str(e):
            print("\n❌ Requested format not available. Listing available formats...")
            list_formats(url)
            print("\n⚡ Falling back to 'best' format...\n")
            downloader(url, 'best')

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)



def main():
    print_project_info()
    while True:
        print("1. Video\n2. Audio")
        try:
            option = 1
            url = "give any url"
        except:
            continue

        if option == 1:
            quality = video()
            downloader(url, quality)
            break
        elif option == 2:
            quality = 'bestaudio/best'
            downloader(url, quality)
            break
        else:
            # clear_screen()
            continue




if __name__ == "__main__":
    main()
