"""
ScreenAI - AI-powered screen assistant (Gemini versiyonu - ücretsiz)
Hotkey ile ekranı yakalar, soruyu AI ile cevaplar.
"""

import sys
import time
import threading
import subprocess
from datetime import datetime

try:
    import mss
except ImportError:
    print("❌ 'mss' bulunamadı. Lütfen: pip3 install mss")
    sys.exit(1)

try:
    from pynput import keyboard
except ImportError:
    print("❌ 'pynput' bulunamadı. Lütfen: pip3 install pynput")
    sys.exit(1)

try:
    import google.generativeai as genai
except ImportError:
    print("❌ 'google-generativeai' bulunamadı. Lütfen: pip3 install google-generativeai")
    sys.exit(1)

try:
    import pyperclip
except ImportError:
    print("❌ 'pyperclip' bulunamadı. Lütfen: pip3 install pyperclip")
    sys.exit(1)

try:
    from PIL import Image
except ImportError:
    print("❌ 'pillow' bulunamadı. Lütfen: pip3 install Pillow")
    sys.exit(1)

import os

# ──────────────────────────────────────────────
# AYARLAR
# ──────────────────────────────────────────────
HOTKEY = {keyboard.Key.cmd, keyboard.KeyCode.from_char('j')}

API_KEY = os.environ.get("GEMINI_API_KEY", "")

SYSTEM_PROMPT = """Sen hızlı ve doğru cevap veren bir asistansın.
Ekran görüntüsündeki soruyu veya görevi analiz et.
Eğer bir soru varsa: Sadece cevabı ver, açıklama yapma.
Eğer bir form/metin kutusu varsa: Doldurulacak metni ver.
Cevabın direkt kullanılabilir olsun — kopyala yapıştır hazır.
Türkçe veya İngilizce, sayfadaki dile göre cevap ver."""

SCREENSHOT_QUALITY = 70
MAX_WIDTH = 1280
# ──────────────────────────────────────────────


class ScreenAI:
    def __init__(self):
        genai.configure(api_key=API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")
        self.current_keys = set()
        self.processing = False

    def capture_screen(self) -> Image.Image:
        with mss.mss() as sct:
            monitor = sct.monitors[1]
            screenshot = sct.grab(monitor)
            img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
            if img.width > MAX_WIDTH:
                ratio = MAX_WIDTH / img.width
                new_size = (MAX_WIDTH, int(img.height * ratio))
                img = img.resize(new_size, Image.LANCZOS)
            return img

    def ask_ai(self, img: Image.Image) -> str:
        response = self.model.generate_content([
            SYSTEM_PROMPT + "\n\nEkrandaki soruyu veya görevi analiz et ve direkt cevabı ver.",
            img
        ])
        return response.text

    def show_overlay(self, answer: str, elapsed: float):
        pyperclip.copy(answer)

        short_answer = answer[:100] + "..." if len(answer) > 100 else answer
        notification_script = f'''
        display notification "{short_answer.replace('"', "'")}" ¬
            with title "ScreenAI ✓ ({elapsed:.1f}s)" ¬
            subtitle "Cevap clipboard'a kopyalandı (Cmd+V)"
        '''
        subprocess.Popen(["osascript", "-e", notification_script])

        print(f"\n{'='*60}")
        print(f"⚡ CEVAP ({elapsed:.1f} saniyede)")
        print(f"{'='*60}")
        print(answer)
        print(f"{'='*60}")
        print("✅ Clipboard'a kopyalandı — Cmd+V ile yapıştır\n")

    def process(self):
        if self.processing:
            print("⏳ Zaten işleniyor, bekle...")
            return

        self.processing = True
        start = time.time()

        try:
            print("📸 Ekran yakalanıyor...")
            img = self.capture_screen()
            print(f"   Screenshot: {time.time()-start:.2f}s")

            print("🤖 Gemini analiz ediyor...")
            t2 = time.time()
            answer = self.ask_ai(img)
            print(f"   AI yanıt: {time.time()-t2:.2f}s")

            elapsed = time.time() - start
            self.show_overlay(answer, elapsed)

        except Exception as e:
            print(f"❌ Hata: {e}")
        finally:
            self.processing = False

    def on_press(self, key):
        self.current_keys.add(key)
        if all(k in self.current_keys for k in HOTKEY):
            print(f"\n🔑 Hotkey algılandı! [{datetime.now().strftime('%H:%M:%S')}]")
            threading.Thread(target=self.process, daemon=True).start()

    def on_release(self, key):
        self.current_keys.discard(key)
        if key == keyboard.Key.esc:
            print("\n👋 Çıkılıyor...")
            return False

    def run(self):
        if not API_KEY:
            print("❌ GEMINI_API_KEY bulunamadı!")
            print("   Çözüm: export GEMINI_API_KEY='buraya-keyin'")
            sys.exit(1)

        print(f"""
╔══════════════════════════════════════╗
║         ScreenAI v1.0                ║
║  AI-Powered Screen Assistant         ║
╠══════════════════════════════════════╣
║  Hotkey : Cmd+J                      ║
║  Çıkış  : ESC                        ║
║  Model  : Gemini 2.5 Flash (free)    ║
╚══════════════════════════════════════╝

✅ Hazır! Cmd+J ile ekranı analiz et...
""")

        with keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        ) as listener:
            listener.join()


if __name__ == "__main__":
    app = ScreenAI()
    app.run()