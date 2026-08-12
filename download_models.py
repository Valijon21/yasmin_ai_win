import os
import urllib.request
import zipfile
import shutil

MODELS_DIR = "models"
VOSK_URL = "https://alphacephei.com/vosk/models/vosk-model-small-uz-0.22.zip"
PIPER_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/uz/uz_UZ/mq/medium/uz_UZ-mq-medium.onnx"
PIPER_JSON_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/uz/uz_UZ/mq/medium/uz_UZ-mq-medium.onnx.json"

def download_and_extract_vosk():
    vosk_target_dir = os.path.join(MODELS_DIR, "vosk-model-uz")
    if os.path.exists(vosk_target_dir) and len(os.listdir(vosk_target_dir)) > 0:
        print("Vosk model already exists.")
        return

    print("Downloading Vosk Uzbek model (this may take a minute)...")
    zip_path = os.path.join(MODELS_DIR, "vosk.zip")
    urllib.request.urlretrieve(VOSK_URL, zip_path)

    print("Extracting Vosk model...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(MODELS_DIR)

    os.remove(zip_path)
    
    # Rename extracted folder to "vosk-model-uz"
    extracted_folder = os.path.join(MODELS_DIR, "vosk-model-small-uz-0.22")
    if os.path.exists(extracted_folder):
        if os.path.exists(vosk_target_dir):
            shutil.rmtree(vosk_target_dir)
        os.rename(extracted_folder, vosk_target_dir)
        print("Vosk model successfully setup.")

def download_piper():
    piper_dir = os.path.join(MODELS_DIR, "piper-uz")
    if not os.path.exists(piper_dir):
        os.makedirs(piper_dir)

    onnx_path = os.path.join(piper_dir, "uz_UZ-cmu-medium.onnx")
    json_path = os.path.join(piper_dir, "uz_UZ-cmu-medium.onnx.json")

    if os.path.exists(onnx_path) and os.path.exists(json_path):
        print("Piper model already exists.")
        return

    print("Downloading Piper Uzbek model...")
    urllib.request.urlretrieve(PIPER_URL, onnx_path)
    urllib.request.urlretrieve(PIPER_JSON_URL, json_path)
    print("Piper model successfully setup.")

if __name__ == "__main__":
    if not os.path.exists(MODELS_DIR):
        os.makedirs(MODELS_DIR)
        
    download_and_extract_vosk()
    
    try:
        download_piper()
    except Exception as e:
        print(f"Error downloading Piper model: {e}")
        print("Siz Piper modelni qolda yuklashingiz kerak.")

    print("\nBarcha modellar tortib olindi!")
