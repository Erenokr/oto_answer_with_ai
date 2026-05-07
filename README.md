# ScreenAI

AI destekli ekran asistanı. Hotkey'e bas, AI ekranı okusun, cevabı clipboard'a kopyalasın.

## Kurulum (macOS)

```bash
# 1. Kütüphaneleri kur
chmod +x setup.sh && ./setup.sh

# 2. API key'ini ayarla
export GEMINI_API_KEY='...'

# 3. Çalıştır
python3 screenai.py
```

## Kullanım

1. `python3 screenai.py` ile başlat
2. Herhangi bir ekranda **Cmd+J** bas
3. AI ekranı analiz eder (2-5 saniye)
4. Cevap clipboard'a kopyalanır + ekranda gösterilir
5. **Cmd+V** ile yapıştır, gönder

## macOS İzinleri (İlk Kurulumda)

Sistem Ayarları → Gizlilik ve Güvenlik:
- ✅ Erişilebilirlik → Terminal (hotkey için)
- ✅ Ekran Kaydı → Terminal (screenshot için)

## Hotkey Değiştirme

`screenai.py` içinde:
```python
# macOS
HOTKEY = {keyboard.Key.cmd, keyboard.KeyCode.from_char('j')}

# Windows/Linux
HOTKEY = {keyboard.Key.ctrl, keyboard.KeyCode.from_char('j')}
```

## Performans

| Adım | Süre |
|------|------|
| Screenshot | ~0.1s |
| Encode JPEG | ~0.1s |
| Gemini API | ~2-4s |
| **Toplam** | **~2-5s** |

## Mimari

```
Hotkey (Cmd+J)
    ↓
mss → Screenshot (ultra hızlı)
    ↓
Pillow → JPEG compress (küçük boyut = hızlı upload)
    ↓
Gemini API → Analiz + Cevap
    ↓
pyperclip → Clipboard
    ↓
macOS Notification + Dialog Overlay
```

## Grad Projesi için Sunum Noktaları

- **Accessibility Tool**: Görme engelliler için ekran içeriğini analiz eder
- **Productivity Tool**: Hızlı bilgi erişimi, form doldurma yardımı
- **Cross-platform**: Python ile her platformda çalışır
- **Low-latency**: Optimize JPEG + async processing ile 2-5s
- **Privacy**: Ekran görüntüsü sadece anlık olarak API'ya gönderilir, saklanmaz
# oto_answer_with_ai
# oto_answer_with_ai
