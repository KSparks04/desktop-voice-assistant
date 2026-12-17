import subprocess
import webbrowser
APPLICATIONS = {
    "vscode": r"C:\Users\kaiya\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "discord": r"C:\Users\kaiya\OneDrive\Desktop\Discord.exe",
    "spotify": r"spotify:",
    "calculator": r"calculator:",
    
}

def open_application(app_name):
    path = APPLICATIONS.get(app_name)

    if path is None:
        return f"I don't know how to open {app_name}."


    if path.endswith(":"):
        subprocess.Popen(["cmd", "/c", "start", "", path])
   
    else:
        subprocess.Popen([path])
    
    return f"Opening {app_name}."