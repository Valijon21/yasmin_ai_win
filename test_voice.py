from voice import AudioStream, STTEngine, TTSEngine, WakeWordDetector

def run_prototype():
    print("========================================")
    print("Ovoz Tizimi Prototip Testi (Bosqich 0 va 2)")
    print("========================================\n")
    
    # TTS
    tts = TTSEngine()
    if tts.is_ready:
        tts.speak("Salom, men Jarvis tizimining ovozli prototipiman.")
    else:
        print("[OGOHLANTIRISH] Piper TTS moduli yuklanmadi. Bunga model fayli yo'qligi sabab bo'lishi mumkin.")
    
    # Audio
    audio_stream = AudioStream()
    audio_stream.start()
    
    wake_word = WakeWordDetector()
    stt = STTEngine()
    
    print("\nIltimos, 'Jarvis' deb chaqiring...")
    if wake_word.wait_for_wake_word(audio_stream):
        print(">>> Wake word eshitildi!")
        if tts.is_ready:
            tts.speak("Eshitaman, nima deysiz?")
        
        print("\nGapiring...")
        text = stt.listen_once(audio_stream)
        
        print(f">>> Siz aytdingiz: {text}")
        if tts.is_ready and text:
            tts.speak(f"Siz '{text}' dedingiz.")
            
    audio_stream.stop()

if __name__ == "__main__":
    try:
        run_prototype()
    except KeyboardInterrupt:
        print("Dastur to'xtatildi.")
