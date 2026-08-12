# Yasmina AI (Jarvis Voice Assistant) 🎙️

**Yasmina AI** is a professional, offline-first, local voice and chat assistant for Windows platforms. Written in Python, it integrates offline Speech-to-Text (STT) and Text-to-Speech (TTS) models with a cloud-based Gemini AI fallback for general chatbot operations and a beautiful dark-mode CustomTkinter graphical user interface.

---

## 🚀 Key Features

*   **Offline speech recognition:** Processes Uzbek speech locally on Windows using the **Vosk STT** engine.
*   **Offline text to speech:** Speaks out answers locally using the **Piper TTS ONNX** speech synthesis engine.
*   **Local Intent Engine:** Fast native fuzzy matching for system controls (opening local applications, locking screen, altering volume, performing chrome Google searches) with priority over cloud AI.
*   **Gemini Cloud Fallback:** Integrates Google Gemini API to answer general reasoning questions when local intents don't match, featuring full speech synthesis of responses.
*   **Modern Audio Visualizer:** High-fidelity UI featuring real-time microphone volume visualizer canvas and custom button layouts.

---

## 🛠️ Tech Stack & Core Libraries

- **UI Framework:** CustomTkinter (Modern Tkinter wrappers)
- **Natural Language Parsing:** Rapidfuzz (high-speed Levenshtein-based fuzzy matching)
- **Speech Engine:**
  - `vosk` (offline STT model)
  - `piper-tts` (offline ONNX TTS model)
- **System Automation:** Windows Win32 API (`ctypes`), `webbrowser`, `subprocess`
- **Testing:** `pytest` unit/integration suite

---

## 📦 Directory Structure

```
Yasmin_AI_APP/
│
├── actions/                  # System automation classes (opening files, volume control)
│   ├── action_base.py        # Base interface for actions
│   └── system_actions.py     # Concrete windows control actions in Uzbek
│
├── brain/                    # NLU and Intent Recognition
│   ├── command_engine.py     # Fuzzy match processor
│   ├── intent_registry.py    # Intent list & command phrases registry
│   └── ai_layer.py           # Gemini LLM cloud helper
│
├── core/                     # Application core
│   ├── app_controller.py     # App execution loop controller
│   ├── config_manager.py     # YAML configuration reader/writer
│   └── event_bus.py          # Pub-Sub event dispatcher
│
├── gui/                      # CustomTkinter graphical windows
│   └── app.py                # Visual panels, sidebar, settings, visualizer
│
├── voice/                    # Audio IO and voice streams
│   ├── audio_utils.py        # PCM stream helpers
│   ├── wake_word.py          # Wake-word detection logic
│   ├── stt_engine.py         # Vosk STT processor
│   └── tts_engine.py         # Piper TTS wrapper
│
├── docs/                     # Comprehensive architecture and systems docs
├── download_models.py        # Script to download necessary Vosk & Piper models
├── config.yaml               # Application config file
├── main.py                   # Main entry point to run the application
└── requirements.txt          # Python dependencies
```

---

## ⚙️ Quick Start

Follow these steps to set up and run Yasmina AI locally on Windows:

### 1. Requirements
Ensure you are using **Python 3.11** or similar on a Windows PC.

### 2. Clone and Setup Environment
Navigate to your repository and initialize a virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\activate
```
Install the package dependencies:
```powershell
pip install -r requirements.txt
```

### 3. Download Offline Models (Mandatory)
Before starting the application, you must run the model bootstrapper to download the offline Uzbek Speech model weights to the `models/` directory:
```powershell
python download_models.py
```

### 4. Running the Application
Launch the GUI-based voice assistant:
```powershell
python main.py
```
Or run the terminal-only prototype stream to test microphone and speakers:
```powershell
python test_voice.py
```

---

## 🗣️ Supported Commands in Uzbek (Local Intents)

Yasmina AI matches voice instructions with local actions using a 75%+ score threshold.

1.  **Help (`help_info`):**
    *   *"Nimalar qila olasan?"* | *"Buyruqlar ro'yxati"* | *"Imkoniyatlaring qanday?"*
2.  **Browser searches (`browser_open`):**
    *   *"Google dan [so'z] qidir"* | *"Wikipediyadan [so'z] izlash"* | *"Google ga kirish"*
3.  **Music player (`music_control`):**
    *   *"Youtube dan [musiqa nomi] qo'shiq qo'y"* | *"musiqa qo'y"*
4.  **Local apps launcher (`file_open`):**
    *   *"wordni ochish"* | *"telegramni och"* | *"kalkulyatorni ochish"* (Looks up Windows shortcut files).
5.  **Windows settings (`system_control`):**
    *   *"ovozni balandlatish"* | *"ovozni pasaytirish"* | *"ekranni bloklash"* (Windows lock Workstation API).

---

## 🤝 Contributing

Contributions are welcome! Please submit a Pull Request or file an issue.

## 📄 License
This project is licensed under the [MIT License](LICENSE).
