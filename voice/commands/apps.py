import subprocess
import os

def open_chrome():
    paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]

    for path in paths:
        if os.path.exists(path):
            subprocess.Popen(path)
            return True

    return False


def open_vscode():
    paths = [
        r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe"
    ]

    expanded = os.path.expandvars(paths[0])

    if os.path.exists(expanded):
        subprocess.Popen(expanded)
        return True

    return False


def open_notepad():
    subprocess.Popen("notepad.exe")
    return True


def open_calculator():
    subprocess.Popen("calc.exe")
    return True