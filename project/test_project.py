from project import video, list_formats, download_hook
import os
import yt_dlp, pytest


url = 'give any url'

def test_video():
    assert video('2') == 'bestvideo[height<=720]+bestaudio/best'
    assert video('3') == 'bestvideo[height<=1080]+bestaudio/best'
    assert video('1') == 'bestvideo[height<=480]+bestaudio/best'
    assert video('4') == 'bestvideo[height<=2160]+bestaudio/best'
    assert video('sadfjk') == 'Invalid input'


def test_download_hook(capsys):
    d = {
    'status': 'downloading',
    '_percent_str': '45.3%',
    '_speed_str': '1.2MiB/s',
    '_eta_str': '00:30'
    }

    download_hook(d)

    captured = capsys.readouterr()
    assert "Downloading... 45.3%" in captured.out
    assert "Speed: 1.2MiB/s" in captured.out
    assert "ETA: 00:30" in captured.out

    d['status'] = 'finished'
    download_hook(d)
    captured = capsys.readouterr()  # capture new output after finished call
    assert "Download finished, finalizing..." in captured.out


def test_list_formats(capsys):
    # Example URL for testing (short, public video)

    # Run the function
    list_formats(url)

    # Capture output
    captured = capsys.readouterr()

    # Assertions
    assert "Available formats" in captured.out  # Header text
    assert "Could not list formats" not in captured.out  # Should not print an error
