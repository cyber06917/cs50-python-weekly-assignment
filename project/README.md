Youtube Video Downloader
Video Demo: none

Description:
This is a command-line YouTube video downloader written in Python. The goal was to create a small, functional script that can fetch and save videos or audio from YouTube without relying on a graphical interface. While working on it, I learned more about Python scripting, handling third-party libraries, and how YouTube streams its media.

The script is built on top of the yt-dlp library, which takes care of extracting video and audio from YouTube. YouTube often provides higher-quality video and audio as separate streams, especially for resolutions above 720p. In those cases, a separate tool called FFmpeg is used to merge them into a single playable file.

FFmpeg requirement:
FFmpeg is not a Python package — it’s a standalone program that needs to be installed on your system. After installation, it should be added to your operating system’s PATH so the script can detect and use it automatically. If FFmpeg isn’t installed, the script will still work, but it can only download combined streams, which usually means lower quality than what’s possible with FFmpeg.

How the script behaves:

If FFmpeg is detected, the script provides quality options and can download separate video and audio streams, then merge them into a single file.

If FFmpeg is not detected, it will skip the merge step and download the best single-stream format available.

There’s no manual “audio-only” or “video-only” mode at the moment. The script is designed to always return a complete playable file.

Practical notes:

You can run the script directly from a terminal or command prompt.

Downloads are saved in the current working directory unless you modify the script to change the location.

If a video is age-restricted, region-locked, or otherwise unavailable, you may need to provide YouTube cookies for authentication.

For longer videos, especially in higher quality, expect larger file sizes and longer processing times if merging is required.

While the main reason for building this was to practice and understand Python better, the script works well enough for everyday use cases where you just want to quickly save a YouTube video for offline viewing. It’s not overloaded with features, but it handles the basics and adapts to whether or not FFmpeg is available.
