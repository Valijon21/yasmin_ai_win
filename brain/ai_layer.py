import socket
try:
    import google.generativeai as genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

from core.config_manager import config
from core.logger import logger

class AILayer:
    def __init__(self):
        self.is_ready = False
        self.chat_session = None
        self._setup()

    def _setup(self):
        if not GENAI_AVAILABLE:
            logger.warning("google-generativeai module not installed.")
            return

        api_key = config.get_api_key()
        if api_key:
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel("gemini-1.5-flash")
                self.chat_session = self.model.start_chat(history=[])
                self.is_ready = True
                logger.info("Gemini API initialized successfully.")
            except Exception as e:
                logger.error(f"Gemini API init failed: {e}")
                self.is_ready = False
        else:
            logger.warning("No Gemini API key found in config.")
            self.is_ready = False

    def update_api_key(self, api_key: str):
        config.set_api_key(api_key)
        self._setup()

    def is_online(self) -> bool:
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=2)
            return True
        except OSError:
            return False

    def get_local_response(self, text: str) -> str:
        text = text.lower().strip()
        
        # Simple Uzbek greetings and common chat matchings
        if any(w in text for w in ["salom", "assalom", "qaleysan", "qalay", "ahvollar", "qalaysan"]):
            return "Salom! Men Yasminaman, sizga qanday yordam bera olaman?"
        if any(w in text for w in ["isming nima", "o'zing haqida", "kim san", "kim o'zi"]):
            return "Mening ismim Yasmina. Sizning shaxsiy desktop ovozli yordamchingizman."
        if any(w in text for w in ["yaratgan", "muallif", "yozgan", "yaratdi"]):
            return "Meni CustomTkinter va Python yordamida o'zbek professional dasturchilari yaratishgan."
        if any(w in text for w in ["rahmat", "sog' bo'l", "arzimaydi"]):
            return "Arziydi! Siz ham sog' bo'ling. Yordam berganimdan xursandman."
        if any(w in text for w in ["xayr", "ko'rishguncha", "hayr", "xafta"]):
            return "Xayr! Ko'rishguncha, kuningiz xayrli o'tsin."
            
        # Default conversational offline fallback
        return "Siz bilan oflayn suhbatlashayotganimdan xursandman! Har qanday murakkab savollaringizga javob topishim uchun Gemini API kalitini kiritishingiz va internetga ulanishingiz lozim."

    def ask(self, text: str) -> str:
        if not self.is_online():
            return self.get_local_response(text)
            
        if not self.is_ready:
            self._setup()
            if not self.is_ready:
                return self.get_local_response(text)

        try:
            prompt = f"Sen 'Yasmina' ismli O'zbekistonda yaratilgan yordamchisan. Iltimos, o'zbek tilida qisqa javob ber: {text}"
            response = self.chat_session.send_message(prompt)
            if response.text:
                return response.text
            return "Sizning so'rovingizga javob topa olmadim."
        except Exception as e:
            logger.error(f"Gemini API call failed: {e}")
            return self.get_local_response(text)
