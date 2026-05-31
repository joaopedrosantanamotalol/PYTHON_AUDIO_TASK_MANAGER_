import os
import platform
import subprocess


def open_web_browser():
    if platform.system() == "Windows":
        os.startfile("https://google.com")
        return True

    subprocess.Popen(["exo-open", "--launch", "WebBrowser"])
    return True


def open_file_manager():
    if platform.system() == "Windows":
        os.startfile(".")
        return True

    subprocess.Popen(["exo-open", "--launch", "FileManager"])
    return True


def open_terminal():
    if platform.system() == "Windows":
        subprocess.Popen(["cmd"])
        return True

    subprocess.Popen(["xfce4-terminal"])
    return True


EXECUTORS = {
    "web browser": open_web_browser,
    "file manager": open_file_manager,
    "terminal emulator": open_terminal
}