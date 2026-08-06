import os
import subprocess


def open_downloads():
    subprocess.Popen(f'explorer "{os.path.join(os.path.expanduser("~"), "Downloads")}"')
    return True


def open_documents():
    subprocess.Popen(f'explorer "{os.path.join(os.path.expanduser("~"), "Documents")}"')
    return True


def open_desktop():
    subprocess.Popen(f'explorer "{os.path.join(os.path.expanduser("~"), "Desktop")}"')
    return True


def open_pictures():
    subprocess.Popen(f'explorer "{os.path.join(os.path.expanduser("~"), "Pictures")}"')
    return True


def open_music():
    subprocess.Popen(f'explorer "{os.path.join(os.path.expanduser("~"), "Music")}"')
    return True


def open_videos():
    subprocess.Popen(f'explorer "{os.path.join(os.path.expanduser("~"), "Videos")}"')
    return True