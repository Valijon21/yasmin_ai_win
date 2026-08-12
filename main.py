import sys
import threading
from core.config_manager import config
from core.event_bus import event_bus
from core.app_controller import AppController
from gui.app import JarvisApp
from voice import AudioStream, STTEngine, TTSEngine, WakeWordDetector
from brain import CommandEngine, AILayer
from core.logger import logger

class JarvisSystem:
    def __init__(self):
        self.controller = AppController()
        self.is_listening = False
        
        self.app = JarvisApp(on_api_key_update=self.on_api_key_update)
        
        # UI Listeners
        event_bus.subscribe("GUI_ADD_LOG", lambda data: self.app.add_log(data.get('message', ''), data.get('sender', 'System')))
        event_bus.subscribe("STATUS_CHANGE", lambda data: self.app.update_status(data.get('text', ''), data.get('mode', 'normal')))
        event_bus.subscribe("GUI_USER_INPUT", self.on_text_input)
        event_bus.subscribe("GUI_MIC_CLICK", self.on_mic_click)
        event_bus.subscribe("MIC_VOLUME", self.on_mic_volume)
        
        threading.Thread(target=self.init_modules, daemon=True).start()

    def on_mic_click(self, data=None):
        if getattr(self, 'is_listening', False):
            if hasattr(self, 'stt'):
                self.stt.cancel_listening = True
        else:
            if hasattr(self, 'wake_word'):
                self.wake_word.bypass_wake_word = True

    def on_mic_volume(self, volume):
        self.app.after(0, lambda: self.app.update_volume(volume))

    def on_text_input(self, text):
        event_bus.publish("STATUS_CHANGE", {"text": "Matn tahlil qilinmoqda...", "mode": "warning"})
        from utils.threading_utils import run_in_thread
        run_in_thread(self.process_text_command, text)
        
    def process_text_command(self, text):
        action = getattr(self, 'command_engine', None)
        if not action: return
        
        act = action.process(text)
        res = act.execute(text)
        if not res:
            res = self.ai_layer.ask(text)
            
        event_bus.publish("GUI_ADD_LOG", {"sender": "Yasmina", "message": res})
        if hasattr(self, 'tts') and self.tts.is_ready:
            self.tts.speak(res)
        event_bus.publish("STATUS_CHANGE", {"text": "Kutish rejimi (Yasmina)", "mode": "normal"})

    def on_api_key_update(self, new_key):
        event_bus.publish("API_KEY_UPDATED", new_key)
        if hasattr(self, 'ai_layer'):
            self.ai_layer.update_api_key(new_key)
        event_bus.publish("GUI_ADD_LOG", {"sender": "System", "message": "API Kaliti muvaffaqiyatli saqlandi!"})

    def init_modules(self):
        event_bus.publish("STATUS_CHANGE", {"text": "Tizimlar yuklanmoqda...", "mode": "warning"})
        
        self.tts = TTSEngine()
        self.stt = STTEngine()
        self.wake_word = WakeWordDetector(wake_word="yasmina")
        
        self.command_engine = CommandEngine()
        self.ai_layer = AILayer()
        
        self.audio_stream = AudioStream()
        self.audio_stream.start()

        self.controller.start()
        event_bus.publish("GUI_ADD_LOG", {"sender": "System", "message": "Tizim muvaffaqiyatli ishga tushdi."})
        
        self.run_logic_loop()

    def run_logic_loop(self):
        import time
        while self.controller.is_running:
            event_bus.publish("STATUS_CHANGE", {"text": "Kutish rejimi (Yasmina)", "mode": "normal"})
            self.is_listening = False
            
            if not self.wake_word.is_ready:
                logger.error("WakeWord tizimi tayyor emas (Model xatosi). 3 soniya kutamiz...")
                time.sleep(3)
                continue
                
            if self.wake_word.wait_for_wake_word(self.audio_stream):
                event_bus.publish("STATUS_CHANGE", {"text": "Tinglayapman... (Gapiring)", "mode": "active"})
                self.is_listening = True
                if self.tts.is_ready:
                    self.tts.speak("Eshitaman")
                
                text = self.stt.listen_once(self.audio_stream)
                self.is_listening = False
                
                if text:
                    event_bus.publish("USER_SPEAK", text)
                    event_bus.publish("GUI_ADD_LOG", {"sender": "Siz", "message": text})
                    self.process_text_command(text)

    def run(self):
        self.app.mainloop()
        event_bus.publish("SYSTEM_EXIT")
        if hasattr(self, 'audio_stream'):
            self.audio_stream.stop()

if __name__ == "__main__":
    try:
        system = JarvisSystem()
        system.run()
    except Exception as e:
        logger.error(f"Critical error: {e}")
