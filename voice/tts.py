import pyttsx3

class TTS:
    def __init__(self):
        self.engine = pyttsx3.init()
        # Attempt to find an appropriate voice
        voices = self.engine.getProperty('voices')
        for voice in voices:
            # We look for something sounding like Uzbek, or just use the default
            name_lower = voice.name.lower()
            if "uzbek" in name_lower or "uz" in str(getattr(voice, 'languages', '')):
                self.engine.setProperty('voice', voice.id)
                break
                
        self.engine.setProperty('rate', 150) # Standard speed

    def speak(self, text: str):
        print(f"[Jarvis Speaks]: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")
