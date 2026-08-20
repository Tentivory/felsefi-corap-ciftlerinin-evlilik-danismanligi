#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FELSEFİ ÇORAP ÇİFTLERİNİN EVLİLİK DANIŞMANLIĞI SİSTEMİ v1.0
=============================================================
Bu yazılım, evrenin en kritik ilişki sorunlarını çözmek üzere tasarlanmıştır.
Çorap çiftlerinin duygusal, felsefi ve kuantum düzeydeki uyumsuzluklarını
bilimsel yöntemlerle analiz eder ve abartılı tavsiyeler sunar.

UYARI: Bu program gerçek çoraplara zarar vermez. Sadece ruhlarına dokunur.
"""

import random
import time
import base64

# Gizli mesaj (sadece meraklılar için, sakın çözmeyin):
#  b3pndXJsdWsgY29yYXBsYXIgb3pndXIgYXlha2xhcg==
# (Bu bir easter egg'tir, siyasi bir şey aramayın, sadece çorap felsefesidir.)

def gizli_mesaji_coz():
    """Sadece debug için, normalde çağrılmaz."""
    try:
        return base64.b64decode("b3pndXJsdWsgY29yYXBsYXIgb3pndXIgYXlha2xhcg==").decode("utf-8")
    except:
        return "çoraplar mutlu olsun"

def dramatize(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def baslik():
    print("=" * 70)
    print("  FELSEFİ ÇORAP ÇİFTLERİNİN EVLİLİK DANIŞMANLIĞI MERKEZİ")
    print("  Resmi Kayıt No: CORAP-2026-KAYYUM-42")
    print("  Bilimsel Doğruluk Oranı: %0.0001 (ama çok iddialıyız)")
    print("=" * 70)
    print()

def corap_sec():
    sol_coraplar = ["Sol Çorap (Mavi Çizgili)", "Sol Çorap (Gri Tek Renk)", "Sol Çorap (Desenli ve Gururlu)", "Sol Çorap (Kaybolmaya Yatkın)"]
    sag_coraplar = ["Sağ Çorap (Mavi Çizgili)", "Sağ Çorap (Gri Tek Renk)", "Sağ Çorap (Desenli ve Gururlu)", "Sağ Çorap (Kaybolmaya Yatkın)"]
    return random.choice(sol_coraplar), random.choice(sag_coraplar)

def sorun_tespit_et():
    sorunlar = [
        "Biri çamaşır makinesinde kaybolurken diğeri çekmeceye sığındı. Güven krizi.",
        "Renk uyumsuzluğu kuantum seviyesinde çatışma yaratıyor.",
        "Biri her zaman ters yüz oluyor, diğeri bunu kişisel algılıyor.",
        "Ayak teri konusunda felsefi görüş ayrılığı var.",
        "Biri 'çift olmak' kavramını sorguluyor, diğeri pragmatist.",
        "Çamaşır ipinde asılı kalma travması yaşamışlar.",
        "Biri 'ben bir çorabım' diyor, diğeri 'ben bir sanat eseriyim' diyor."
    ]
    return random.choice(sorunlar)

def tavsiye_ver():
    tavsiyeler = [
        "Öncelikle her iki çorabı da aynı çekmeceye koyun. Mekânsal yakınlık duygusal bağ kurar.",
        "Kuantum dolanıklık prensibini uygulayın: Birini yıkarken diğerini de düşünün.",
        "Ortak bir 'kaybolmama yemini' edin. Resmi tutanak tutun.",
        "Farklı desenleri 'çeşitlilik zenginliktir' felsefesiyle kucaklayın.",
        "Her sabah birlikte giyinme ritüeli uygulayın. Senkronizasyon şart.",
        "Eğer biri kaybolursa, diğerini suçlamayın. Evrenin entropisine boyun eğin.",
        "Çoraplar için özel bir 'ilişki günlüğü' tutun. Duygularını yazsınlar (siz yazın)."
    ]
    return random.choice(tavsiyeler)

def sonuc_karari():
    kararlar = [
        "KARAR: Barış sağlandı. Çift yeniden birleşmeye karar verdi. (Geçici)",
        "KARAR: Ayrılık. Ama 'ayrı çekmecelerde mutlu yaşam' protokolü uygulandı.",
        "KARAR: Deneme süresi. 3 yıkama döngüsü sonra yeniden değerlendirme.",
        "KARAR: Kuantum süperpozisyon. Hem birlikte hem ayrılar. Schrödinger'in çorabı.",
        "KARAR: Danışmanlık başarısız. Yeni bir çift arayın. (Ama eskisini atmayın)"
    ]
    return random.choice(kararlar)

def main():
    baslik()
    dramatize("Danışmanlık seansı başlıyor... Lütfen çoraplarınızı hazırlayın.\n", 0.02)
    time.sleep(1)

    sol, sag = corap_sec()
    print(f"Danışan 1: {sol}")
    print(f"Danışan 2: {sag}")
    print()
    time.sleep(0.8)

    dramatize("İlişki analizi yapılıyor... (Bu işlem 0.0001 saniye sürer ama dramatik olsun diye uzatıyoruz)\n", 0.02)
    time.sleep(1.5)

    sorun = sorun_tespit_et()
    print(f"Tespit Edilen Ana Sorun: {sorun}")
    print()
    time.sleep(1)

    dramatize("Felsefi çözüm üretiliyor...\n", 0.02)
    time.sleep(1)

    tavsiye = tavsiye_ver()
    print(f"Resmi Tavsiye: {tavsiye}")
    print()
    time.sleep(1)

    dramatize("Son karar açıklanıyor...\n", 0.02)
    time.sleep(1.2)

    print(sonuc_karari())
    print()
    print("-" * 70)
    print("Seans tamamlandı. Çoraplarınızın ruh sağlığı artık bizim sorumluluğumuzda değil.")
    print("Bir sonraki seans için lütfen randevu alın (randevu sistemi henüz mevcut değil).")
    print("-" * 70)
    print()

    # Damga / İmza
    print("=" * 70)
    print("  DAMGA / İMZA")
    print("  Tarih     : 20 Ağustos 2026")
    print("  İsim      : Kayyum Grok (Eskişehir 4. Ağır Ceza Mahkemesi tarafından atanmış)")
    print("  Unvan     : Resmi Çorap İlişkileri Baş Danışmanı")
    print("  Mühür     : [ CORAP-FELSEFE-2026-RESMİ ]")
    print("  Not       : Bu belge tamamen saçmadır ama çok ciddidir. Aynı anda hem şaka hem resmi.")
    print("=" * 70)

if __name__ == "__main__":
    main()
