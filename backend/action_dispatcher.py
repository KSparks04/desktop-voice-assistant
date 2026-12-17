from datetime import datetime
import webbrowser
import subprocess

from capabilities.app_launcher import open_application, APPLICATIONS
from capabilities.system_info import get_battery_status
from capabilities.file_manager import open_folder, FOLDERS

def dispatch_action(ai_result:dict):
    """
    Validate an AI-generated action and execute
    the corresponding approved function.
    """
    if not isinstance(ai_result, dict):
        return "I couldn't understand that request."
    action = ai_result.get("action")
    target = ai_result.get("target", "")
    if not isinstance(action, str):
        return "I couldn't understand that request."

    if not isinstance(target, str):
        return "I couldn't understand that request."

    action = action.strip().lower()
    target = target.strip().lower()


    try:
        if action == "chat":
            message = ai_result.get("message", "")
            if isinstance(message, str):
                return message[:1000]
            return "I'm not sure how to respond."

        elif action == "open_application":
            if target == "browser":
                webbrowser.open_new("https://www.google.com")
                return f"Opening {target}."
            if target not in APPLICATIONS:
                return "That application isn't on my approved list."

            open_application(target)
            return f"Opening {target}."

        elif action == "battery_status":
            return "JARVIS Battery at "+ get_battery_status() + "%"

        elif action == "open_folder":
            if target not in FOLDERS:
                return "That folder isn't on my approved list."

            open_folder(target)
            return f"Opening your {target} folder."

        else:
            return "That action isn't supported."

    except Exception:
        return "Sorry, I couldn't complete that action."