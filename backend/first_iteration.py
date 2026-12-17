from speech import speak
from commands import process_command
import speech_recognition as sr
import asyncio
import ai.ollama_provider as op
from action_dispatcher import dispatch_action
def main():


    print("Desktop Voice Assistant")
    print("Assistant is ready!")
    speak("Assistant is ready!")

    r = sr.Recognizer()
    

    
    
    with sr.Microphone() as source:
        print("Calibrating microphone...")
        r.adjust_for_ambient_noise(source, duration=1)
        while(True):
            try:
                print("Assistant: Listening...")
                audio = r.listen(source)
                   
                cmd = r.recognize_google(audio).strip().lower()
                print("You: ",cmd)
                response = op.get_ai_response(cmd)
                
                message = dispatch_action(response)
                print(f"Assistant: {message}")
                speak(message)

                if(cmd == "quit" or cmd == "exit"):
                    break
            except sr.UnknownValueError:
                print(f"Assistant: Sorry, I did not get that")
                speak("Sorry, I did not get that")
    print("Assistant: Shutting down...")    
    

if __name__ == "__main__":
    main()