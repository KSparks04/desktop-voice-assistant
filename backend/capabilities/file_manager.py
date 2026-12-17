from pathlib import Path
import subprocess

FOLDERS = {
    "downloads":Path.home() / "Downloads"

}

def open_folder(folder_name):
    path = FOLDERS.get(folder_name.lower())

    if path is None:
        return f"I don't know how to open {path}."
    if not path.is_dir():
        return f"{folder_name} could not be found."
    subprocess.Popen(["explorer", path])

    return f"Opening {folder_name}..."
