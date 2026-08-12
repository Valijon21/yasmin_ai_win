import yaml
import os
import keyring
from typing import Any

class ConfigManager:
    def __init__(self, config_file="config.yaml", app_name="JarvisAssistant"):
        self.config_file = config_file
        self.app_name = app_name
        self.config = {
            "theme": "dark",
            "wake_word": "jarvis",
            "offline_fallback": True,
            "voice_speed": 150
        }
        self.load()

    def load(self):
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)
                    if data:
                        self.config.update(data)
            except Exception as e:
                print(f"Error loading config.yaml: {e}")
        else:
            self.save()

    def save(self):
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                yaml.dump(self.config, f)
        except Exception as e:
            print(f"Error saving config.yaml: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        self.config[key] = value
        self.save()

    def set_api_key(self, api_key: str):
        try:
            keyring.set_password(self.app_name, "gemini_api_key", api_key)
        except keyring.errors.KeyringError as e:
            print(f"Keyring error (fallback to config.yaml): {e}")
            self.set("gemini_api_key", api_key)

    def get_api_key(self) -> str:
        try:
            key = keyring.get_password(self.app_name, "gemini_api_key")
            if not key:
                key = self.get("gemini_api_key", "")
            return key if key else ""
        except keyring.errors.KeyringError:
            return self.get("gemini_api_key", "")

config = ConfigManager()
