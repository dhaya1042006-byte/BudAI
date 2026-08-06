import os
import ctypes
import subprocess

PS_SCRIPT = os.path.join(os.path.dirname(__file__), "systemControl.ps1")

VK_VOLUME_MUTE = 0xAD
VK_VOLUME_DOWN = 0xAE
VK_VOLUME_UP = 0xAF


def shutdown():
    os.system("shutdown /s /t 0")
    return True


def restart():
    os.system("shutdown /r /t 0")
    return True


def sleep():
    ctypes.windll.powrprof.SetSuspendState(False, True, False)
    return True


def lock():
    ctypes.windll.user32.LockWorkStation()
    return True


# ==========================================================
# Volume Control
# ==========================================================

def get_volume():
    try:
        res = subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", PS_SCRIPT, "-Action", "GetVolume"],
            capture_output=True, text=True, timeout=5
        )
        return int(res.stdout.strip())
    except Exception:
        return 50


def set_volume(level: int):
    level = max(0, min(100, level))
    try:
        subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", PS_SCRIPT, "-Action", "SetVolume", "-Value", str(level)],
            capture_output=True, text=True, timeout=5
        )
        return f"Volume set to {level}%"
    except Exception as e:
        return f"Failed to set volume: {e}"


def increase_volume(amount: int = 10):
    curr = get_volume()
    return set_volume(curr + amount)


def decrease_volume(amount: int = 10):
    curr = get_volume()
    return set_volume(curr - amount)


def toggle_mute():
    ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 0, 0)
    ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 2, 0)
    return "Toggled mute"


# ==========================================================
# Brightness Control
# ==========================================================

def get_brightness():
    try:
        res = subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", PS_SCRIPT, "-Action", "GetBrightness"],
            capture_output=True, text=True, timeout=5
        )
        return int(res.stdout.strip())
    except Exception:
        return 50


def set_brightness(level: int):
    level = max(0, min(100, level))
    try:
        subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", PS_SCRIPT, "-Action", "SetBrightness", "-Value", str(level)],
            capture_output=True, text=True, timeout=5
        )
        return f"Brightness set to {level}%"
    except Exception as e:
        return f"Failed to set brightness: {e}"


def increase_brightness(amount: int = 10):
    curr = get_brightness()
    return set_brightness(curr + amount)


def decrease_brightness(amount: int = 10):
    curr = get_brightness()
    return set_brightness(curr - amount)