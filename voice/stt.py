import json
import queue
import sys
import sounddevice as sd
from vosk import Model, KaldiRecognizer
from src.core.config import config

q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status, file=sys.stderr)
    q.put(bytes(indata))

class STT:
    def __init__(self):
        self.model_path = config.get("voice_model_path", "model")
        print(f"Initializing STT with model: {self.model_path}")
        try:
            self.model = Model(self.model_path)
            self.recognizer = KaldiRecognizer(self.model, 16000)
            self.is_ready = True
        except Exception as e:
            print(f"Failed to load Vosk model at {self.model_path}: {e}")
            self.is_ready = False

    def listen(self) -> str:
        if not self.is_ready:
            print("STT model not ready.")
            return ""
        
        try:
            with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                                   channels=1, callback=callback):
                print("Listening for speech...")
                while True:
                    data = q.get()
                    if self.recognizer.AcceptWaveform(data):
                        result = json.loads(self.recognizer.Result())
                        text = result.get("text", "")
                        if text:
                            return text
        except KeyboardInterrupt:
            return ""
        except Exception as e:
            print(f"Error in STT: {e}")
            return ""
