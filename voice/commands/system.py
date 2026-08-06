import os
import ctypes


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