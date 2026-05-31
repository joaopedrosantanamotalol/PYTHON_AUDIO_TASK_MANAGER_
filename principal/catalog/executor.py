import platform
import os
import subprocess


def open_web_browser():
    sistema = platform.system()

    if sistema == "Windows":
        # abre o navegador padrão do sistema
        os.startfile("https://www.google.com")
        return True

    if sistema == "Linux":
        # abre o browser padrão do sistema Linux
        subprocess.Popen(["exo-open", "--launch", "WebBrowser"])
        return True

    return False


def open_file_manager():
    sistema = platform.system()

    if sistema == "Windows":
        os.startfile(".")
        return True

    if sistema == "Linux":
        subprocess.Popen(["exo-open", "--launch", "FileManager"])
        return True

    return False