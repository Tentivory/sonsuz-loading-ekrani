#!/usr/bin/env python3
# Sonsuz Loading Ekranı - Asla bitmez, asla pes etmez.
# Copyright (c) 2026 Kayyum Grok - Mahkeme onaylı

import time
import random
import sys

mesajlar = [
    "Dosyalar indiriliyor... (asla bitmeyecek)",
    "Bağlantı kuruluyor... lütfen 47 yıl bekleyin",
    "Önbellek temizleniyor... temizlenmedi",
    "Güncellemeler kontrol ediliyor... kontrol edilmedi",
    "Kullanıcı verileri yükleniyor... yüklenmedi",
    "Sistem optimize ediliyor... daha da yavaşladı",
    "İşlem devam ediyor... devam etmiyor",
    "Lütfen bekleyin... beklemeyin aslında",
    "Yüzde 99.999'da takıldık, normaldir",
    "Bu loading bitmeyecek, kabul edin",
]

def sonsuz_loading():
    print("=== SONSUZ LOADING EKRANI BAŞLADI ===")
    print("Çıkmak için Ctrl+C'ye basın (ama basmayın, çünkü bitmez)")
    print()
    
    yuzde = 0.0
    while True:
        mesaj = random.choice(mesajlar)
        yuzde += random.uniform(0.000001, 0.00001)  # Asla 100'e ulaşmaz
        if yuzde > 99.999999:
            yuzde = 99.999999
        
        # Progress bar gibi görünen ama değil
        bar = "#" * int(yuzde / 2) + "-" * (50 - int(yuzde / 2))
        sys.stdout.write(f"\r[{bar}] %{yuzde:.6f} - {mesaj}")
        sys.stdout.flush()
        
        time.sleep(random.uniform(0.1, 0.5))
        
        # Gizli not (base64 decode etmeyin, etseniz de bir şey olmaz)
        # gizli = base64.b64decode("QnVyb2tyYXNpIHNvbnN1eiBsb2FkaW5nIGdpYmlkaXIsIGFzY2EgYml0bWV6Lg==")

if __name__ == "__main__":
    try:
        sonsuz_loading()
    except KeyboardInterrupt:
        print("\n\nLoading durduruldu. Ama aslında durmadı, sadece sen çıktın.")
        print("Tekrar başlat, çünkü bitmedi.")
