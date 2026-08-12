from typing import Dict, List, Type
from actions.action_base import ActionBase
from actions.system_actions import DefaultAction, BrowserAction, MusicAction, FileOpenAction, SystemControlAction, HelpAction

class IntentRegistry:
    def __init__(self):
        # Maps an intent group to a concrete Action class
        self.intent_actions: Dict[str, Type[ActionBase]] = {
            "browser_open": BrowserAction,
            "music_control": MusicAction,
            "file_open": FileOpenAction,
            "system_control": SystemControlAction,
            "help_info": HelpAction,
            "default": DefaultAction
        }
        
        # Maps phrases to intent groups for fuzzy matching
        self.phrases: Dict[str, str] = {
            # Help / Capabilities info
            "nimalar qila olasan": "help_info",
            "yordam berish": "help_info",
            "buyruqlar ro'yxati": "help_info",
            "imkoniyatlaring qanday": "help_info",
            "nimalar qo'lingdan keladi": "help_info",
            
            # Browser
            "brauzerni ochish": "browser_open",
            "internetni ochish": "browser_open",
            "google ga kirish": "browser_open",
            "google dan qidir": "browser_open",
            "googledan qidirish": "browser_open",
            "wikipedia dan qidirish": "browser_open",
            "chromeda qidirish": "browser_open",
            "chromeda googledan qidirish": "browser_open",
            "chromeni ochib googledan qidirish": "browser_open",
            "google qidirib topib ber": "browser_open",
            "googleda qidirib topib ber": "browser_open",
            "chrome qidirib topib ber": "browser_open",
            "googledan topib ber": "browser_open",
            "chromeda topib ber": "browser_open",
            "google": "browser_open",
            "googledan": "browser_open",
            "googleda": "browser_open",
            "chrome": "browser_open",
            "chromeda": "browser_open",
            "wikipedia": "browser_open",
            "wikipediyadan": "browser_open",
            
            # Music
            "musiqa qo'y": "music_control",
            "qo'shiq qo'yish": "music_control",
            "youtube dan qo'shiq qo'y": "music_control",
            "youtube dan musiqa qo'yish": "music_control",
            
            # Files & Apps
            "xujjatni och": "file_open",
            "faylni ochish": "file_open",
            "excel jadvalimni och": "file_open",
            "wordni ochish": "file_open",
            "excelni ochish": "file_open",
            "bloknotni ochish": "file_open",
            "kalkulyatorni ochish": "file_open",
            "telegramni ochish": "file_open",
            "chromeni ochish": "file_open",
            "spotify ni ochish": "file_open",
            "ilovani ochish": "file_open",
            "dasturni ochish": "file_open",
            
            # System Volume & Control
            "ovozni balandroq qilish": "system_control",
            "ovozni balandlatish": "system_control",
            "ovozni ko'tarish": "system_control",
            "ovozni pasaytirish": "system_control",
            "ovozni o'chirish": "system_control",
            "ekranni bloklash": "system_control",
            "ekranni qulflash": "system_control"
        }

    def get_action(self, intent_name: str) -> ActionBase:
        action_class = self.intent_actions.get(intent_name, DefaultAction)
        return action_class()

intent_registry = IntentRegistry()
