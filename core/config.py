import os
import json
from typing import Any

class ConfigManager:
    def __init__(self, app_name="JarvisAI"):
        self.app_dir = os.path.join(os.getenv("LOCALAPPDATA", os.path.expanduser("~")), app_name)
        self.config_file = os.path.join(self.app_dir, "config.json")
        
        self.default_config = {
            "gemini_api_key": "",
            "voice_model_path": "model",  # Default relative path to Vosk model
            "wake_word": "jarvis",
            "theme": "dark",
            "microphone_index": None
        }
        
        self.config = self.default_config.copy()
        self._ensure_dir()
        self.load()

    def _ensure_dir(self):
        if not os.path.exists(self.app_dir):
            os.makedirs(self.app_dir)

    def load(self):
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    self.config.update(loaded)
            except Exception as e:
                print(f"Error loading config: {e}")
        else:
            self.save()

    def save(self):
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        self.config[key] = value
        self.save()

# Global instance to be used across modules
config = ConfigManager()
