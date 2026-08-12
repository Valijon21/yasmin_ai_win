import sounddevice as sd
import queue
import sys
import numpy as np

class AudioStream:
    def __init__(self, samplerate=16000, channels=1):
        self.samplerate = samplerate
        self.channels = channels
        self.q = queue.Queue()
        self.stream = None
        self.is_running = False

    def callback(self, indata, frames, time, status):
        if status:
            print(status, file=sys.stderr)
        self.q.put(bytes(indata))
        try:
            data = np.frombuffer(indata, dtype=np.int16)
            if len(data) > 0:
                rms = np.sqrt(np.mean(data.astype(np.float64)**2))
            else:
                rms = 0.0
            # 1200.0 represents sound level division for human speech loudness
            volume = float(min(rms / 1200.0, 1.0))
            from core.event_bus import event_bus
            event_bus.publish("MIC_VOLUME", volume)
        except Exception:
            pass

    def start(self):
        if not self.is_running:
            self.stream = sd.RawInputStream(samplerate=self.samplerate, blocksize=8000, 
                                            dtype='int16', channels=self.channels, 
                                            callback=self.callback)
            self.stream.start()
            self.is_running = True

    def stop(self):
        if self.is_running and self.stream:
            self.stream.stop()
            self.stream.close()
            self.is_running = False
            # Clear queue
            while not self.q.empty():
                self.q.get()

    def get_data(self, timeout=None):
        try:
            return self.q.get(timeout=timeout)
        except queue.Empty:
            return None
