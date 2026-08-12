# Yasmina AI Ovozli Yordamchisi — Buyruqlar Qo'llanmasi

Ushbu professional qo'llanmada **Yasmina AI** (Jarvis Voice Assistant) loyihasini ishga tushirish, sozlash va undan foydalanish bo'yicha to'liq buyruqlar, amallar hamda ovozli so'rovlar tizimi bayon etilgan.

---

## 📌 1. Tizim Talablari va Tayyorgarlik

Dasturni muvaffaqiyatli ishga tushirish va sinab ko'rish uchun terminal yordamida quyidagi amallarni bajaring:

### ⚙️ Virtual muhitni faollashtirish (Virtual Environment)
Windows operatsion tizimida PowerShell yoki CMD orqali loyiha papkasiga o'tib, virtual muhitni yoqing:
```powershell
# Virtual muhitni yoqish
.\venv\Scripts\activate
```

### 📥 Kerakli modellar va fayllarni yuklab olish
Yasmina AI ovozli ishlashi uchun **Vosk** (Speech-to-Text - Oflayn nutqni aniqlash) va **Piper** (Text-to-Speech - Oflayn matnni ovozga aylantirish) modellaridan foydalanadi. Oflayn model fayllarini avtomatlashtirilgan tarzda yuklash uchun quyidagi buyruqni bering:
```powershell
python download_models.py
```
*Bu buyruq `models/` nomli papka yaratadi va Vosk Uzbek kichik modelini hamda Piper o'zbek tili model fayllarini yuklab joylashtiradi.*

---

## ⚡ 2. Dasturni Ishga Tushirish

### 🖥️ Grafika interfeysli (GUI) to'liq dasturni ochish
Asosiy foydalanuvchi interfeysini va yordamchining to'liq ovozli rejimini faollashtirish uchun:
```powershell
python main.py
```
*Dastur yoqilganda chiroyli Dark (qora) rejimdagi interfeys ochiladi. Mikrofon faollashib, fon rejimida foydalanuvchining chaqiruvini kutadi.*

### 🎙️ Ovoz tizimining terminal prototipini sinash (Test rejimida)
Faqat terminal orqali ovozli kirish/chiqish oqimini va Wake-word (chaqiruv so'zi) modulini tezkor tekshirish uchun:
```powershell
python test_voice.py
```
*Ushbu buyruq terminalda ochiladi va sizdan `"Jarvis"` deb chaqirishni so'raydi. U eshitgach, gapirishingiz mumkin va aytgan gaplaringizni STT orqali yozib, TTS orqali qayta gapirib beradi.*

### 🧪 Testlarni ishga tushirish (Unit Tests)
Buyruqlar tahlilchisi (Command Engine) kabi kod mantiqlarini tekshirish uchun `pytest` testlarini quyidagicha yo'llang:
```powershell
pytest test_commands.py
```

---

## 🗣️ 3. Ovozli va Matnli Buyruqlar Ro'yxati

Yasmina AI tizimida ovozli va matnli buyruqlarni tekshiradigan **CommandEngine** moduli joylashgan. U **Rapidfuzz** kutubxonasidan foydalanib noaniq matnlarni (fuzzy matching) moslashtiradi (moslik 75% dan yuqori bo'lganda buyruq bajariladi va u har doim Sun'iy intellektdan yuqori ustuvorlikka ega).

Siz yozishingiz yoki gapirishingiz mumkin bo'lgan buyruqlar va ularning tuzilishi quyidagicha:

### 1. Yordam va Imkoniyatlar (`help_info`)
Tizim nimalar qila olishini bilish uchun beriladigan savollar:
* *"Nimalar qila olasan?"*
* *"Yordam berish"*
* *"Buyruqlar ro'yxati"*
* *"Imkoniyatlaring qanday?"*
* *"Nimalar qo'lingdan keladi?"*

### 2. Brauzer va Qidiruv amallari (`browser_open`)
Brauzerni ochish yoki internetdan tezkor ma'lumot izlash uchun:
* **Brauzerni ochish:** `"brauzerni ochish"`, `"internetni ochish"`, `"google ga kirish"`, `"chrome"`
* **Google orqali qidiruv:**
  * *"Google dan [qidirilayotgan narsa] qidir"*
  * *"Chrome-dan [qidirilayotgan narsa] topib ber"*
  * *"Chrome-da internetdan [qidirilayotgan narsa] qidirish"*
* **Vikipediya orqali qidiruv:**
  * *"Wikipediyadan [so'z] qidirish"*
  * *"Wiki dan [so'z] izlah"*
  *(Masalan: *"Wikipediyadan Al-Xorazmiy topib ber"*)*

### 3. YouTube da Musiqa/Qo'shiqlar (`music_control`)
* **YouTube Musicni ochish:** `"musiqa qo'y"`, `"qo'shiq qo'yish"`
* **Aniq qo'shiqni YouTube orqali qo'yish:**
  * *"Youtube dan [musiqa/ijrochi nomi] qo'shiq qo'y"*
  * *"Youtube da [musiqa nomi] eshitaylik"*
  *(Masalan: *"Youtube dan Sherali Jo'rayev qo'y"*, *"Youtube da sokin musiqa eshitaylik"*)*

### 4. Lokal Ilova va Dasturlarni ishga tushirish (`file_open`)
Kompyuterda o'rnatilgan Windows dasturlarini tezkor ochish (dastur qidiriladi, topilmasa standart Fayl Menejeri (Explorer) ochiladi):
* **Hujjat yoki Fayl menejeri:** `"excel jadvalimni och"`, `"xujjatni och"`, `"faylni ochish"`
* **Dasturlarni ochish:**
  * *"[dastur nomi]ni ochish"* yoki *"[dastur nomi]ni och"* (masalan: *"wordni ochish"*, *"excelni ochish"*, *"telegramni ochish"*, *"kalkulyatorni ochish"*, *"bloknotni ochish"*, *"spotify ni ochish"*)

### 5. Kompyuter Muhitini Boshqarish (`system_control`)
Kompyuteringizning tizim sozlamalarini ovoz orqali real vaqtda o'zgartirish:
* **Ovozni ko'tarish:** `"ovozni balandroq qilish"`, `"ovozni balandlatish"`, `"ovozni ko'tarish"`
* **Ovozni pasaytirish:** `"ovozni pasaytirish"`, `"ovozni pasaytir"`
* **Ovozni o'chirish/yoqish (Mute/Unmute):** `"ovozni o'chirish"`, `"mute"`
* **Ekranni qulflash (Windows Lock):** `"ekranni bloklash"`, `"ekranni qulflash"`

---

## 🧠 4. Sun'iy Intellekt (AI Rejimi) va Gemini Kaliti

Agar siz aytgan gap yuqoridagi 5 ta turga mansub buyruqlarga mos tushmasa (yoki mos kelish foizi past bo'lsa), Yasmina AI uni bulutli sun'iy intellektga yuboradi:

1. **Gemini API integratsiyasi:** Interfeys (GUI) oynasidagi pastki chap burchakda turgan "Sozlamalar" (Gear ⚙️) tugmasini bosing va o'z **Gemini API kalitingizni** kiritib, **"Saqlash"** tugmasini bosing.
2. Dastur endi chatbot formatida ishlaydi, bevosita sizning har qanday dunyoviy savolingizga javob beradi va uni o'zbek tilida ovoz chiqarib o'qiydi.
3. API kaliti `config.yaml` da yoki foydalanuvchining tizim muhitida saqlanadi.

---

## 🛠️ 5. Loyha sozlamalari (`config.yaml`)

Loyhadagi `config.yaml` faylini qo'lda tahrirlash orqali quyidagi parametrlarni moslashtirish mumkin:
```yaml
offline_fallback: true       # Oflayn rejimga o'tish imkoniyati (true/false)
theme: dark                  # GUI mavzusi (dark/light)
voice_speed: 150             # O'zbekcha gapirish ovoz tezligi
wake_word: jarvis            # Chaqiruv buyrug'i (yoki yasmina)
```

---

*Qo'llanma loyhaning ichki manba kodlaridan olingan eng so'nggi struktura asosida tayyorlandi. Loyxa bilan ishlashda qiyinchiliklar tug'ilsa yoki yangi buyruqlar mantiqini qo'shmoqchi bo'lsangiz, `brain/intent_registry.py` va `actions/system_actions.py` fayllarini o'rganib chiqishingiz mumkin.*
