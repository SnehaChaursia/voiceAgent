import sys
from voice_handler import VoiceHandler
from agent import AIAgent
import time

def main():
    print("--- Voice-Based AI Agent Starting ---")
    try:
        voice = VoiceHandler()
        agent = AIAgent()
    except Exception as e:
        print(f"Initialization Error: {e}")
        print("Please ensure GROQ_API_KEY is set in .env and dependencies are installed.")
        return

    voice.speak("Hello! I am your AI assistant. How can I help you today?")

    while True:
        try:
            # Capture speech
            text = voice.listen()
            
            if text:
                if "exit" in text.lower() or "stop" in text.lower() or "goodbye" in text.lower():
                    voice.speak("Goodbye!")
                    break
                
                # Process with AI
                response = agent.process_input(text)
                
                # Speak response
                voice.speak(response)
            
            # Simple cooling period
            time.sleep(0.1)

        except KeyboardInterrupt:
            print("\nStopping...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            time.sleep(2)

if __name__ == "__main__":
    main()
