


from services.ai_service import AIService
from services.speech_service import SpeechService
from database.conversation_repository import ConversationRepository
from services.conversation_session import conversation_session
from action_dispatcher import dispatch_action
from services.wake_word_service import WakeWordService
def main(bridge=None,stop_event=None):

    def publish(event, status, message, **extra):
        if bridge:
            bridge.publish(event, status, message, **extra)
    ai_service = AIService()
    speech_service = SpeechService()
    repository = ConversationRepository()
    wake_word_service = WakeWordService()

    conversation_id = conversation_session.get_active()

    if conversation_id is None:
        conversation_id = repository.create_conversation("Voice Conversation")
        conversation_session.set_active(conversation_id)

        publish(
            "conversation_created",
            "idle",
            "New conversation started.",
            conversation_id=conversation_id
        )

    print("Desktop Voice Assistant")
    print("Assistant is ready!")
    speech_service.speak("Assistant is ready!")

   
    
    speech_service.calibrate()
    while stop_event is None or not stop_event.is_set():
        try:
            
                
            
            publish("waiting", "idle", "Waiting for wake word...")
            wake_word_service.wait_for_wake_word()

            
            publish("wake_detected", "listening", "I'm listening...")
            cmd = speech_service.listen()
            
            conversation_id = conversation_session.get_active()
            if conversation_id is None:
                conversation_id = repository.create_conversation("Voice Conversation")
                conversation_session.set_active(conversation_id)
            
            conversation_history = repository.get_messages(conversation_id)
            
            print("You: ",cmd)
            publish(
                "transcript_received",
                "processing",
                cmd,
                transcript=cmd
            )
            repository.save_message(conversation_id,"user",cmd)

            if cmd in ("quit", "exit"):
                publish(
                    "assistant_shutdown",
                    "idle",
                    "Shutting down..."
                )
                break
          
            
            print("Assistant: Processing...")
            publish(
                "processing",
                "processing",
                "Understanding your request..."
            )

            response = ai_service.interpret_intent(cmd, conversation_history)
            
           
            if response["action"] == "chat":
                print("Assistant: Generating response...")
                publish(
                    "response_started",
                    "processing",
                    "Executing requested action..."
                )
                message = ""
                for chunk in ai_service.stream_response(cmd, conversation_history):
                    message += chunk
                    publish(
                        "response_chunk",
                        "processing",
                        chunk,
                        chunk=chunk
                    )
                publish(
                    "response_completed",
                    "speaking",
                    "Response generated.",
                    response=message
                )
                repository.save_message(conversation_id,"assistant",message)
                print(f"Assistant: {message}")

            else:
                publish(
                    "action_started",
                    "processing",
                    "Executing requested action..."
                )
                message = dispatch_action(response)
                repository.save_message(conversation_id,"assistant",message)
                print(f"Assistant: {message}")
                publish(
                    "action_completed",
                    "speaking",
                    message,
                    response=message
                )

            publish(
                "speaking",
                "speaking",
                message
            )
            speech_service.speak(message)

            if(cmd == "quit" or cmd == "exit"):
                break
        # except sr.UnknownValueError:
        #     message = "Sorry, I did not get that."

        #     print(f"Assistant: {message}")
        #     publish("transcription_error", "speaking", message)
        #     speech_service.speak(message)
        
            
        except Exception as e:
            print(f"Assistant error: {e}")
            publish("error", "error", "Something went wrong.")

    wake_word_service.close()
    print("Assistant: Shutting down...") 
    exit(0)   
    

if __name__ == "__main__":
    main()