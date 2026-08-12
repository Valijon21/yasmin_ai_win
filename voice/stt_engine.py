import json
from vosk import Model, KaldiRecognizer
from voice.audio_utils import AudioStream

class STTEngine:
    def __init__(self, model_path: str = "models/vosk-model-uz"):
        self.model_path = model_path
        self.is_ready = False
        self.cancel_listening = False
        try:
            print(f"Loading Vosk model from {self.model_path}...")
            self.model = Model(self.model_path)
            self.recognizer = KaldiRecognizer(self.model, 16000)
            self.is_ready = True
        except Exception as e:
            from core.logger import logger
            logger.error(f"Failed to load Vosk model at {self.model_path}: {e}", exc_info=True)

    def listen_once(self, audio_stream: AudioStream) -> str:
        if not self.is_ready: 
            return ""
        
        self.cancel_listening = False
        while audio_stream.is_running:
            if getattr(self, 'cancel_listening', False):
                self.cancel_listening = False
                return ""
            data = audio_stream.get_data(timeout=0.2)
            if not data: 
                continue
            
            if self.recognizer.AcceptWaveform(data):
                result = json.loads(self.recognizer.Result())
                text = result.get("text", "")
                if text:
                    return text
        return ""
