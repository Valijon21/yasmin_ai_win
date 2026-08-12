import json
from vosk import Model, KaldiRecognizer
from voice.audio_utils import AudioStream

class WakeWordDetector:
    def __init__(self, model_path="models/vosk-model-uz", wake_word="jarvis"):
        self.model_path = model_path
        self.wake_word = wake_word.lower()
        self.is_ready = False
        self.bypass_wake_word = False
        try:
            print(f"Loading WakeWord model from {self.model_path} for word '{self.wake_word}'...")
            self.model = Model(self.model_path)
            self.recognizer = KaldiRecognizer(self.model, 16000, f'["{self.wake_word}", "[unk]"]')
            self.is_ready = True
        except Exception as e:
            from core.logger import logger
            logger.error(f"Failed to load Wake Word model: {e}", exc_info=True)

    def wait_for_wake_word(self, audio_stream: AudioStream) -> bool:
        if not self.is_ready: 
            return False
        
        self.bypass_wake_word = False
        
        while audio_stream.is_running:
            if self.bypass_wake_word:
                self.bypass_wake_word = False
                return True
                
            data = audio_stream.get_data(timeout=0.2)
            if not data: 
                continue
            
            if self.recognizer.AcceptWaveform(data):
                result = json.loads(self.recognizer.Result())
                text = result.get("text", "")
                if self.wake_word in text:
                    return True
        return False
