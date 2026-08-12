import google.generativeai as genai
from src.core.config import config

class AIRouter:
    def __init__(self):
        self.api_key = config.get("gemini_api_key", "")
        self.is_ready = False
        if self.api_key:
            self._setup_gemini(self.api_key)
        else:
            print("No Gemini API key found in config. AI Layer disabled.")

    def _setup_gemini(self, api_key: str):
        try:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel("gemini-1.5-flash")
            self.chat_session = self.model.start_chat(history=[])
            self.is_ready = True
            print("AIRouter initialized with Gemini.")
        except Exception as e:
            print(f"Failed to initialize Gemini API: {e}")
            self.is_ready = False

    def update_api_key(self, api_key: str):
        config.set("gemini_api_key", api_key)
        self.api_key = api_key
        self._setup_gemini(api_key)

    def process_query(self, text: str) -> str:
        if not self.is_ready:
            return "Kechirasiz, Gemini API kaliti sozlanmagan. Iltimos, sozlamalarga kirib kalitni kiriting."
            
        try:
            prompt = f"Sen Jarvis ismli aqlli yordamchisan. Iltimos, quyidagi savolga o'zbek tilida, qisqa va aniq javob ber: {text}"
            response = self.chat_session.send_message(prompt)
            if response.text:
                return response.text
            return "AI javob qaytara olmadi."
        except Exception as e:
            print(f"Error calling Gemini API: {e}")
            return "Kechirasiz, internetga ulanishda yuz bergan xatolik sababli javob bera olmayman."
