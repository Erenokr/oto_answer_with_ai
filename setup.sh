#!/bin/bash
# ScreenAI Setup Script — macOS

echo "╔══════════════════════════════════════╗"
echo "║       ScreenAI Kurulum Scripti       ║"
echo "╚══════════════════════════════════════╝"
echo ""

# Python kontrolü
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 bulunamadı. Homebrew ile kur:"
    echo "   brew install python3"
    exit 1
fi

echo "✅ Python3 bulundu: $(python3 --version)"

# pip ile kütüphaneleri kur
echo ""
echo "📦 Kütüphaneler kuruluyor..."
pip3 install -r requirements.txt

echo ""
echo "╔══════════════════════════════════════╗"
echo "║           Kurulum Tamamlandı!        ║"
echo "╠══════════════════════════════════════╣"
echo "║  Çalıştırmak için:                   ║"
echo "║                                      ║"
echo "║  export GEMINI_API_KEY='...'         ║"
echo "║  python3 screenai.py                 ║"
echo "║                                      ║"
echo "║  ⚠️  macOS'ta ilk çalıştırmada:      ║"
echo "║  Sistem Ayarları → Gizlilik →        ║"
echo "║  Erişilebilirlik → Terminal ✓        ║"
echo "║  Ekran Kaydı → Terminal ✓            ║"
echo "╚══════════════════════════════════════╝"
