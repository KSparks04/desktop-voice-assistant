from datetime import datetime
import webbrowser
import subprocess
from capabilities.app_launcher import open_application
import capabilities.system_info as system_info
from capabilities.file_manager import open_folder
def handle_greeting():
    return "Hello! How can I help?"

def handle_time():
    return "The current time is " + datetime.now().strftime("%I:%M %p")

def handle_browser():
    
    webbrowser.open_new("google.com")
    return "Opening browser..."
def handle_vs():
    return open_application("vscode")
def handle_spotify():
    
    return open_application("spotify")
def handle_calculator():
    subprocess.Popen(["cmd", "/c", "start", "calculator:"])
    return "Opening Calculator..."
def handle_battery():
    return "JARVIS Battery at "+ system_info.get_battery_status() + "%"
def handle_downloads():
    return open_folder("downloads")
def handle_quit():
    return "Exiting"
commands = {
    "hello": handle_greeting,
    "what time is it": handle_time,
    "open browser": handle_browser,
    "launch browser": handle_browser,
    "open calculator":handle_calculator,
    "open vs":handle_vs,
    "open spotify": handle_spotify,
    "battery": handle_battery,
    "open downloads": handle_downloads,
    "quit":handle_quit,
    "exit":handle_quit
}

def process_command(command):
    
    action = commands.get(command)
    if action is None:
        return "I don't recognize that command."
    return action() 