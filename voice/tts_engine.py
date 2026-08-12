import wave
import io
import sounddevice as sd
import traceback
import ctypes
import os
import time

try:
    from piper.voice import PiperVoice
except ImportError:
    PiperVoice = None

try:
    import edge_tts
    import asyncio
except ImportError:
    edge_tts = None

class TTSEngine:
    def __init__(self, model_path: str = "models/piper-uz/uz_UZ-cmu-medium.onnx"):
        self.model_path = model_path
        self.is_ready = True
        self.use_sapi = False
        self.piper_ready = False
        self.temp_mp3 = "temp_voice.mp3"

        # 1. Try loading Piper TTS (as local backup)
        if PiperVoice is not None:
            try:
                print(f"Loading Piper TTS model from {self.model_path}...")
                self.voice = PiperVoice.load(self.model_path)
                self.piper_ready = True
                print("Piper TTS loaded successfully.")
            except Exception as e:
                print(f"Failed to load Piper model: {e}")

        # 2. Setup SAPI5 (as offline backup if Piper fails)
        try:
            import win32com.client
            self.sapi_voice = win32com.client.Dispatch("SAPI.SpVoice")
            self.use_sapi = True
            print("SAPI5 TTS registered as offline fallback.")
        except Exception as e:
            print(f"Failed to initialize SAPI5: {e}")

    def speak(self, text: str):
        print(f"Jarvis (TTS): {text}")
        
        # 1. Try Microsoft Edge Neural Voice (High-quality online)
        if edge_tts is not None:
            try:
                if os.path.exists(self.temp_mp3):
                    try:
                        os.remove(self.temp_mp3)
                    except:
                        pass
                
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                communicate = edge_tts.Communicate(text, "uz-UZ-MadinaNeural")
                loop.run_until_complete(communicate.save(self.temp_mp3))
                loop.close()
                
                if os.path.exists(self.temp_mp3) and os.path.getsize(self.temp_mp3) > 100:
                    abs_path = os.path.abspath(self.temp_mp3)
                    ctypes.windll.winmm.mciSendStringW(f'open "{abs_path}" type mpegvideo alias jarvis_tts', None, 0, 0)
                    ctypes.windll.winmm.mciSendStringW('play jarvis_tts wait', None, 0, 0)
                    ctypes.windll.winmm.mciSendStringW('close jarvis_tts', None, 0, 0)
                    return
            except Exception as e:
                print(f"Edge TTS failed ({e}), falling back to offline engines.")

        # 2. Offline Fallback: SAPI5 or Piper
        if self.use_sapi:
            try:
                self.sapi_voice.Speak(text)
                return
            except Exception as e:
                print(f"SAPI5 Speak failed: {e}")

        if self.piper_ready:
            try:
                audio_stream = io.BytesIO()
                with wave.open(audio_stream, "wb") as wav_file:
                    self.voice.synthesize(text, wav_file)
                audio_stream.seek(0)
                import soundfile as sf
                data, fs = sf.read(audio_stream)
                sd.play(data, fs)
                sd.wait()
            except Exception as e:
                print(f"Piper fallback speak failed: {e}")
