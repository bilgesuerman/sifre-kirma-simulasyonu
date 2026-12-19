# -*- coding: utf-8 -*-
"""
Eğitim Amaçlı Şifre Kırma Simülasyonu
======================================

Bu program, bir güvenlik dersi ödevi kapsamında brute-force (kaba kuvvet)
ve dictionary (sözlük) saldırılarının NASIL çalıştığını gösterir.

ÖNEMLİ GÜVENLİK NOTU:
- Program yalnızca kullanıcının kendi belirlediği YEREL bir test şifresi
  üzerinde çalışır.
- İnternete, gerçek hesaplara veya üçüncü taraf sistemlere HİÇBİR bağlantı
  kurmaz.
- Amaç, zayıf şifrelerin ne kadar kolay kırılabildiğini görerek daha güçlü
  şifreler seçmenin önemini anlamaktır.
"""

import itertools   # Karakter kombinasyonlarını üretmek için
import string       # Hazır karakter kümeleri (harfler, rakamlar) için
import time         # Geçen süreyi ölçmek için
import os           # Sözlük dosyasının yolunu bulmak için


# ---------------------------------------------------------------------------
# 1) BRUTE-FORCE (KABA KUVVET) SALDIRISI
# ---------------------------------------------------------------------------
def brute_force(hedef_sifre, karakter_kumesi, maks_uzunluk):
    """
    Belirli bir karakter kümesindeki tüm olası kombinasyonları
    sırayla deneyerek hedef şifreyi bulmaya çalışır.

    Parametreler:
        hedef_sifre     : Bulunmaya çalışılan test şifresi (str)
        karakter_kumesi : Denenecek karakterler, örn. "abc123" (str)
        maks_uzunluk    : En fazla kaç karakterlik şifre denenecek (int)

    Döndürür:
        (bulundu_mu, denenen_sifre, deneme_sayisi, gecen_sure)
    """
    deneme_sayisi = 0
    baslangic = time.time()

    # 1 karakterden maks_uzunluk karaktere kadar tüm uzunlukları dene
    for uzunluk in range(1, maks_uzunluk + 1):
        # itertools.product: karakter kümesinin 'uzunluk' tekrarlı
        # tüm sıralı kombinasyonlarını üretir (örn. aa, ab, ac, ...)
        for kombinasyon in itertools.product(karakter_kumesi, repeat=uzunluk):
            deneme_sayisi += 1
            aday = "".join(kombinasyon)   # ('a','b') -> "ab"

            # Her 100.000 denemede bir ilerlemeyi ekrana yazdır
            if deneme_sayisi % 100000 == 0:
                print(f"  ... {deneme_sayisi:,} deneme yapıldı "
                      f"(son aday: {aday})")

            # Aday şifre hedefle eşleşti mi?
            if aday == hedef_sifre:
                gecen_sure = time.time() - baslangic
                return (True, aday, deneme_sayisi, gecen_sure)

    # Döngü bittiyse şifre bu ayarlarla bulunamadı
    gecen_sure = time.time() - baslangic
    return (False, None, deneme_sayisi, gecen_sure)


# ---------------------------------------------------------------------------
# 2) DICTIONARY (SÖZLÜK) SALDIRISI
# ---------------------------------------------------------------------------
def dictionary_attack(hedef_sifre, kelime_listesi):
    """
    Önceden hazırlanmış bir kelime listesindeki her kelimeyi sırayla
    deneyerek hedef şifreyi bulmaya çalışır.

    Parametreler:
        hedef_sifre    : Bulunmaya çalışılan test şifresi (str)
        kelime_listesi : Denenecek kelimelerin listesi (list[str])

    Döndürür:
        (bulundu_mu, denenen_kelime, deneme_sayisi, gecen_sure)
    """
    deneme_sayisi = 0
    baslangic = time.time()

    for kelime in kelime_listesi:
        kelime = kelime.strip()   # Satır sonundaki boşluk/yeni satırı temizle
        if not kelime:
            continue              # Boş satırları atla
        deneme_sayisi += 1

        if kelime == hedef_sifre:
            gecen_sure = time.time() - baslangic
            return (True, kelime, deneme_sayisi, gecen_sure)

    gecen_sure = time.time() - baslangic
    return (False, None, deneme_sayisi, gecen_sure)


# ---------------------------------------------------------------------------
# 3) YARDIMCI FONKSİYONLAR
# ---------------------------------------------------------------------------
def sozluk_yukle(dosya_adi="wordlist.txt"):
    """
    Program ile aynı klasördeki sözlük dosyasını okur ve
    kelimeleri bir liste olarak döndürür.
    """
    # Bu .py dosyasının bulunduğu klasörü baz al (çalışma dizininden bağımsız)
    klasor = os.path.dirname(os.path.abspath(__file__))
    yol = os.path.join(klasor, dosya_adi)

    try:
        with open(yol, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"[HATA] '{dosya_adi}' bulunamadı. Boş liste kullanılıyor.")
        return []


def sonucu_yazdir(bulundu, deger, deneme_sayisi, gecen_sure):
    """Saldırı sonucunu okunaklı biçimde ekrana basar."""
    print("\n" + "-" * 50)
    if bulundu:
        print(f"[+] ŞİFRE BULUNDU: '{deger}'")
    else:
        print("[-] Şifre bu ayarlarla BULUNAMADI.")
    print(f"    Denenen kombinasyon sayısı : {deneme_sayisi:,}")
    print(f"    Geçen süre                 : {gecen_sure:.4f} saniye")
    if gecen_sure > 0:
        print(f"    Saniyedeki deneme (hız)    : "
              f"{deneme_sayisi / gecen_sure:,.0f} deneme/sn")
    print("-" * 50)


# ---------------------------------------------------------------------------
# 4) TERMINAL MENÜSÜ
# ---------------------------------------------------------------------------
def menu():
    """Basit bir terminal menüsü gösterir ve kullanıcı seçimini yönetir."""
    print("=" * 50)
    print("   EĞİTİM AMAÇLI ŞİFRE KIRMA SİMÜLASYONU")
    print("   (Yalnızca yerel test verisi ile çalışır)")
    print("=" * 50)

    # Kullanıcı kendi test şifresini belirler
    hedef_sifre = input("\nTest etmek istediğiniz şifreyi girin: ").strip()

    while True:
        print("\n--- MENÜ ---")
        print("1) Brute-force (kaba kuvvet) saldırısı")
        print("2) Dictionary (sözlük) saldırısı")
        print("3) Test şifresini değiştir")
        print("0) Çıkış")

        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            # Karakter kümesini kullanıcıya seçtir
            print("\nKarakter kümesi seçin:")
            print("  a) Sadece küçük harfler (a-z)")
            print("  b) Küçük harf + rakamlar (a-z, 0-9)")
            print("  c) Sadece rakamlar (0-9)")
            k = input("Seçiminiz (a/b/c): ").strip().lower()

            if k == "a":
                kumel = string.ascii_lowercase
            elif k == "b":
                kumel = string.ascii_lowercase + string.digits
            elif k == "c":
                kumel = string.digits
            else:
                print("Geçersiz seçim, varsayılan: küçük harfler.")
                kumel = string.ascii_lowercase

            try:
                maks = int(input("Maksimum şifre uzunluğu (örn. 4): ").strip())
            except ValueError:
                print("Geçersiz sayı, varsayılan 4 kullanılıyor.")
                maks = 4

            print("\n[*] Brute-force saldırısı başlıyor...")
            sonuc = brute_force(hedef_sifre, kumel, maks)
            sonucu_yazdir(*sonuc)

        elif secim == "2":
            print("\n[*] Sözlük yükleniyor...")
            kelimeler = sozluk_yukle()
            print(f"[*] {len(kelimeler)} kelime yüklendi. Saldırı başlıyor...")
            sonuc = dictionary_attack(hedef_sifre, kelimeler)
            sonucu_yazdir(*sonuc)

        elif secim == "3":
            hedef_sifre = input("\nYeni test şifresi: ").strip()
            print("[*] Test şifresi güncellendi.")

        elif secim == "0":
            print("\nProgramdan çıkılıyor. İyi çalışmalar!")
            break

        else:
            print("Geçersiz seçim, lütfen tekrar deneyin.")


# Program doğrudan çalıştırıldığında menüyü başlat
if __name__ == "__main__":
    menu()
