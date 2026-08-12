import webbrowser
import subprocess
import ctypes
from actions.action_base import ActionBase
from utils.threading_utils import run_in_thread

class DefaultAction(ActionBase):
    def execute(self, text: str = "") -> str:
        return "" # Signals that no system action was taken, should fallback

def launch_in_chrome(url: str) -> bool:
    try:
        subprocess.Popen(["cmd.exe", "/c", "start", "chrome.exe", url])
        return True
    except Exception as e:
        print(f"[actions] Failed to direct launch chrome: {e}")
        return False

class BrowserAction(ActionBase):
    def execute(self, text: str = "") -> str:
        text_lower = text.lower().strip()
        search_query = None
        use_chrome = "chrome" in text_lower
        
        # Suffixes should be sorted by decreasing length to avoid greedy partial match collisions
        search_suffixes = [
            "qidirib topib ber", "qidirib ber", "qidirishni", "qidirish", "qidirib", "qidir",
            "izlashni", "izlash", "izla", 
            "topib ber", "top"
        ]
        
        search_prefixes = [
            "google dan", "google-dan", "google da", "googledan", "googleda",
            "chrome dan", "chrome-dan", "chrome da", "chromeda", 
            "chromeni ochib googledan", "chromeda googledan", "chromeni ochib",
            "google", "chrome"
        ]
        
        for prefix in search_prefixes:
            if prefix in ["google", "chrome"]:
                if text_lower.startswith(prefix + " "):
                    prefix_match = prefix + " "
                else:
                    continue
            else:
                if prefix in text_lower:
                    prefix_match = prefix
                else:
                    continue
                    
            parts = text_lower.split(prefix_match)[-1].strip()
            for suffix in search_suffixes:
                if suffix in parts:
                    raw_query = parts.split(suffix)[0].strip()
                    # Clean trailing/leading Uzbek case suffixes
                    for clean_word in ["da", "dan", "-dan", "ni ochib", "ni", "dagi", "-dagi"]:
                        if raw_query.endswith(clean_word):
                            raw_query = raw_query[:-len(clean_word)].strip()
                        elif raw_query.startswith(clean_word):
                            raw_query = raw_query[len(clean_word):].strip()
                    if raw_query:
                        search_query = raw_query
                        break
            if search_query:
                break
                            
        if not search_query and use_chrome:
            for suffix in search_suffixes:
                if suffix in text_lower:
                    parts = text_lower.split("chrome")[-1]
                    for clean_word in ["da", "ni ochib", "dan", "-dan", "da google dan", "da googledan"]:
                        if parts.startswith(clean_word):
                            parts = parts[len(clean_word):].strip()
                    raw_query = parts.split(suffix)[0].strip()
                    if raw_query.endswith("ni"):
                        raw_query = raw_query[:-2].strip()
                    if raw_query:
                        search_query = raw_query
                        break

        # Fallback if no suffix matched but a prefix matches
        if not search_query:
            for prefix in search_prefixes:
                if prefix in ["google", "chrome"]:
                    if text_lower.startswith(prefix + " "):
                        prefix_match = prefix + " "
                    else:
                        continue
                else:
                    if prefix in text_lower:
                        prefix_match = prefix
                    else:
                        continue
                
                raw_query = text_lower.split(prefix_match)[-1].strip()
                for clean_word in ["ni", "da", "dan", "dagi", "-dan", "-dagi"]:
                    if raw_query.endswith(clean_word):
                        raw_query = raw_query[:-len(clean_word)].strip()
                    elif raw_query.startswith(clean_word):
                        raw_query = raw_query[len(clean_word):].strip()
                if raw_query:
                    search_query = raw_query
                    break

        if search_query:
            url = f"https://www.google.com/search?q={search_query}"
            if use_chrome:
                success = launch_in_chrome(url)
                if success:
                    return f"Google Chrome brauzerida Google dan '{search_query}' qidirilmoqda..."
            
            run_in_thread(webbrowser.open, url)
            return f"Google dan '{search_query}' qidirilmoqda..."

        # 2. Wikipedia queries
        wiki_query = None
        for prefix in ["wikipedia dan", "wikipediyadan", "wiki dan", "wikidan"]:
            if prefix in text_lower:
                for suffix in search_suffixes:
                    if suffix in text_lower:
                        raw_query = text_lower.split(prefix)[-1].split(suffix)[0].strip()
                        for clean_word in ["ni", "da", "dan"]:
                            if raw_query.endswith(clean_word):
                                raw_query = raw_query[:-len(clean_word)].strip()
                        if raw_query:
                            wiki_query = raw_query
                            break
                            
        # Wikipedia direct fallback if no suffix matched
        if not wiki_query:
            for prefix in ["wikipedia dan", "wikipediyadan", "wiki dan", "wikidan", "wikipedia", "wiki"]:
                if prefix in ["wikipedia", "wiki"]:
                    if text_lower.startswith(prefix + " "):
                        prefix_match = prefix + " "
                    else:
                        continue
                else:
                    if prefix in text_lower:
                        prefix_match = prefix
                    else:
                        continue
                
                raw_query = text_lower.split(prefix_match)[-1].strip()
                for clean_word in ["ni", "da", "dan"]:
                    if raw_query.endswith(clean_word):
                        raw_query = raw_query[:-len(clean_word)].strip()
                if raw_query:
                    wiki_query = raw_query
                    break

        if wiki_query:
            url = f"https://uz.wikipedia.org/wiki/{wiki_query}"
            if use_chrome:
                success = launch_in_chrome(url)
                if success:
                    return f"Google Chrome brauzerida Vikipediyadan '{wiki_query}' izlanmoqda..."
            run_in_thread(webbrowser.open, url)
            return f"Vikipediyadan '{wiki_query}' izlanmoqda..."

        # 3. Simple site launches
        if "youtube" in text_lower:
            url = "https://youtube.com"
            if use_chrome:
                success = launch_in_chrome(url)
                if success:
                    return "Google Chrome brauzerida YouTube ochildi."
            run_in_thread(webbrowser.open, url)
            return "YouTube ochildi."
        elif "google" in text_lower:
            url = "https://google.com"
            if use_chrome:
                success = launch_in_chrome(url)
                if success:
                    return "Google Chrome brauzerida Google sahifasi ochildi."
            run_in_thread(webbrowser.open, url)
            return "Google sahifasi ochildi."
        
        url = "https://google.com"
        if use_chrome:
            success = launch_in_chrome(url)
            if success:
                return "Google Chrome brauzeri ochildi."
        run_in_thread(webbrowser.open, url)
        return "Brauzer oynasi ochildi."

class MusicAction(ActionBase):
    def execute(self, text: str = "") -> str:
        text_lower = text.lower().strip()
        music_query = None
        
        for term in ["youtube dan", "yutubdan", "youtube-dan", "youtube da", "youtube-da"]:
            if term in text_lower:
                for suffix in ["qo'shiq qo'y", "musiqa qo'y", "qo'shiq qo'yish", "izla", "qo'y"]:
                    if suffix in text_lower:
                        raw_query = text_lower.split(term)[-1].split(suffix)[0].strip()
                        if raw_query:
                            music_query = raw_query
                            break
        
        if not music_query:
            for suffix in ["qo'shiq qo'y", "musiqa qo'y", "qo'yish", "qo'y", "eshitaylik"]:
                if suffix in text_lower:
                    raw_query = text_lower.split(suffix)[0].strip()
                    if raw_query:
                        music_query = raw_query
                        break
        
        if music_query:
            url = f"https://www.youtube.com/results?search_query={music_query}"
            run_in_thread(webbrowser.open, url)
            return f"YouTube dan '{music_query}' qo'shig'i qo'yilmoqda..."
            
        run_in_thread(webbrowser.open, "https://music.youtube.com")
        return "YouTube Music ochildi."

import os
import time
from ctypes import wintypes

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD)
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("ki", KEYBDINPUT),
        ("mi", MOUSEINPUT),
        ("hi", HARDWAREINPUT)
    ]

class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("union", INPUT_UNION)
    ]

INPUT_KEYBOARD = 1
KEYEVENTF_UNICODE = 0x0004
KEYEVENTF_KEYUP = 0x0002

def type_text(text: str):
    for char in text:
        inputs = INPUT()
        inputs.type = INPUT_KEYBOARD
        inputs.union.ki.wVk = 0
        inputs.union.ki.wScan = ord(char)
        inputs.union.ki.dwFlags = KEYEVENTF_UNICODE
        ctypes.windll.user32.SendInput(1, ctypes.byref(inputs), ctypes.sizeof(INPUT))
        
        inputs_up = INPUT()
        inputs_up.type = INPUT_KEYBOARD
        inputs_up.union.ki.wVk = 0
        inputs_up.union.ki.wScan = ord(char)
        inputs_up.union.ki.dwFlags = KEYEVENTF_UNICODE | KEYEVENTF_KEYUP
        ctypes.windll.user32.SendInput(1, ctypes.byref(inputs_up), ctypes.sizeof(INPUT))
        time.sleep(0.01)

def simulate_windows_search_launch(app_name: str) -> bool:
    VK_LWIN = 0x5B
    VK_RETURN = 0x0D
    KEYEVENTF_KEYUP_PLAIN = 0x0002
    try:
        ctypes.windll.user32.keybd_event(VK_LWIN, 0, 0, 0)
        time.sleep(0.05)
        ctypes.windll.user32.keybd_event(VK_LWIN, 0, KEYEVENTF_KEYUP_PLAIN, 0)
        time.sleep(0.4)
        
        type_text(app_name)
        time.sleep(0.6)
        
        ctypes.windll.user32.keybd_event(VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        ctypes.windll.user32.keybd_event(VK_RETURN, 0, KEYEVENTF_KEYUP_PLAIN, 0)
        return True
    except Exception as e:
        print(f"[actions] Windows search simulation failed: {e}")
        return False

def find_and_open_app(app_name: str) -> bool:
    app_name_clean = app_name.lower().strip()
    if not app_name_clean:
        return False
        
    start_menu_paths = []
    appdata = os.environ.get("APPDATA")
    if appdata:
        start_menu_paths.append(os.path.join(appdata, "Microsoft", "Windows", "Start Menu", "Programs"))
    
    start_menu_paths.append(os.path.join("C:\\", "ProgramData", "Microsoft", "Windows", "Start Menu", "Programs"))
    
    for base_path in start_menu_paths:
        if not os.path.exists(base_path):
            continue
        for root, dirs, files in os.walk(base_path):
            for file in files:
                if file.lower().endswith(".lnk"):
                    shortcut_name = file[:-4].lower()
                    if app_name_clean in shortcut_name:
                        lnk_path = os.path.join(root, file)
                        try:
                            os.startfile(lnk_path)
                            return True
                        except Exception as e:
                            print(f"[actions] Failed to start shortcut {lnk_path}: {e}")
                            
    # Fallback to direct shell execution
    try:
        import os
        os.startfile(app_name_clean)
        return True
    except Exception as e:
        print(f"[actions] Safe execution fallback failed for {app_name_clean}: {e}")
        
    # Ultimate smart fallback: simulate typing in Windows Search
    return simulate_windows_search_launch(app_name_clean)

class FileOpenAction(ActionBase):
    def execute(self, text: str = "") -> str:
        text_lower = text.lower().strip()
        app_name = ""
        
        # Parse application name from query structure
        for term in ["ni ochish", "ni och", "ochish", "och", "ishga tushir"]:
            if term in text_lower:
                app_name = text_lower.split(term)[0].strip()
                # Clean prefix keywords
                for prefix in ["fayl", "dastur", "ilova", "shuningdek"]:
                    if app_name.startswith(prefix):
                        app_name = app_name[len(prefix):].strip()
                break
                
        if not app_name:
            words = text_lower.split()
            if len(words) == 1:
                app_name = words[0]
                
        if app_name:
            # Special manual mappings for common apps in case names differ from shortcuts
            app_mapping = {
                "word": "winword",
                "excel": "excel",
                "bloknot": "notepad",
                "notepad": "notepad",
                "kalkulyator": "calc",
                "calc": "calc",
                "ilova explorer": "explorer",
                "hujjat": "explorer",
                "fayl": "explorer"
            }
            mapped_name = app_mapping.get(app_name, app_name)
            
            success = find_and_open_app(mapped_name)
            if success:
                return f"'{app_name}' ilovasi ochilmoqda."
            else:
                run_in_thread(subprocess.Popen, 'explorer.exe')
                return f"'{app_name}' ilovasini topa olmadim, fayl menejeri ochilmoqda."

        run_in_thread(subprocess.Popen, 'explorer.exe')
        return "Fayl menejeri ochildi."

def change_volume(action):
    VK_VOLUME_UP = 0xAF
    VK_VOLUME_DOWN = 0xAE
    VK_VOLUME_MUTE = 0xAD
    KEYEVENTF_KEYUP = 0x0002
    
    if action == "up":
        for _ in range(5):
            ctypes.windll.user32.keybd_event(VK_VOLUME_UP, 0, 0, 0)
            ctypes.windll.user32.keybd_event(VK_VOLUME_UP, 0, KEYEVENTF_KEYUP, 0)
    elif action == "down":
        for _ in range(5):
            ctypes.windll.user32.keybd_event(VK_VOLUME_DOWN, 0, 0, 0)
            ctypes.windll.user32.keybd_event(VK_VOLUME_DOWN, 0, KEYEVENTF_KEYUP, 0)
    elif action == "mute":
        ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 0, 0)
        ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, KEYEVENTF_KEYUP, 0)

class SystemControlAction(ActionBase):
    def execute(self, text: str = "") -> str:
        text_lower = text.lower()
        if "balandlat" in text_lower or "ko'tar" in text_lower or "balandroq" in text_lower:
            run_in_thread(change_volume, "up")
            return "Ovoz darajasi balandlatildi."
        elif "pasaytir" in text_lower or "pastroq" in text_lower:
            run_in_thread(change_volume, "down")
            return "Ovoz darajasi pasaytirildi."
        elif "ovozni o'chir" in text_lower or "ovozsiz" in text_lower or "mute" in text_lower:
            run_in_thread(change_volume, "mute")
            return "Ovoz yoqildi/o'chirildi."
        elif "blok" in text_lower or "ekranni qulfla" in text_lower or "ekranni yop" in text_lower:
            run_in_thread(subprocess.Popen, 'rundll32.exe user32.dll,LockWorkStation')
            return "Kompyuter ekrani qulflanmoqda."
            
        return "Tizim sozlamasi tushunilmadi."

class HelpAction(ActionBase):
    def execute(self, text: str = "") -> str:
        help_text = (
            "Men quyidagi buyruqlarni bajara olaman:\n"
            "1. Veb sahifalarni ochish (masalan: 'brauzerni ochish', 'google ni ochish')\n"
            "2. Google va Wikipedia orqali qidiruv ('google-dan python darslarini qidir')\n"
            "3. Sayt yoki qo'shiqlarni YouTube dan ochish ('youtube dan sherali qo'shiq qo'y')\n"
            "4. Lokal ofis dasturlarini ishga tushirish ('word ni och', 'excel ni och', 'kalkulyator')\n"
            "5. Ovoz balandligini native boshqarish ('ovozni ko'tar', 'pasaytir', 'ovozni o'chir')\n"
            "6. Kompyuter ekranini qulflash ('ekranni bloklash')\n"
            "Suhbatlashish uchun istalgan savolingizni berishingiz ham mumkin."
        )
        return help_text

