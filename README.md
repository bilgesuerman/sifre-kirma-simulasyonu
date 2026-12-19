# Eğitim Amaçlı Şifre Kırma Simülasyonu

> **AI452 – AI Implementation dersi ödevi**

Bu proje, brute-force (kaba kuvvet) ve
dictionary (sözlük) saldırılarının nasıl çalıştığını gösteren, tamamen **yerel**
ve **eğitim amaçlı** bir Python simülasyonudur.

> ⚠️ Program yalnızca kullanıcının kendi belirlediği test şifresi üzerinde
> çalışır. İnternete bağlanmaz, gerçek hesaplara giriş denemez.

## Dosyalar
- `main.py` — Menü, brute-force ve sözlük saldırısı fonksiyonları
- `wordlist.txt` — Sözlük saldırısı için örnek kelime listesi
- `README.md` — Bu dosya

## Çalıştırma
```bash
python main.py
```

## Kullanılan Algoritmalar

### 1. Brute-force (Kaba Kuvvet)
Belirlenen karakter kümesindeki tüm olası kombinasyonları tek tek dener.
`itertools.product` ile her uzunluk için sıralı kombinasyonlar üretilir.

- **Zaman karmaşıklığı:** O(nᴸ)
  (n = karakter kümesi büyüklüğü, L = şifre uzunluğu)
- Şifre uzadıkça deneme sayısı **üstel** olarak artar. Bu yüzden uzun şifreler
  pratikte kırılamaz hale gelir.

Örnek: 26 küçük harf, 4 karakter → 26⁴ = 456.976 olası kombinasyon.
8 karakter → 26⁸ ≈ 208 milyar kombinasyon.

### 2. Dictionary (Sözlük) Saldırısı
Önceden hazırlanmış yaygın şifre listesini sırayla dener.

- **Zaman karmaşıklığı:** O(m) (m = listedeki kelime sayısı)
- Brute-force'a göre çok daha hızlıdır, **ama** yalnızca listede bulunan
  şifreleri yakalayabilir. Bu, zayıf/yaygın şifrelerin neden tehlikeli
  olduğunu gösterir.

## Güvenlik Açısından Sınırlamalar / Dersler
1. **Uzunluk ve çeşitlilik güvenliği artırır.** Büyük/küçük harf, rakam ve
   sembol karışımı, brute-force maliyetini üstel olarak büyütür.
2. **Yaygın şifreler tehlikelidir.** Sözlük saldırısı `123456` gibi şifreleri
   anında bulur.
3. **Gerçek sistemler ek önlemler kullanır:** hash + salt, deneme sınırlama
   (rate limiting), hesap kilitleme, 2FA. Bu simülasyon bunları içermez;
   sadece saldırı mantığını gösterir.

## Test Senaryoları
| # | Test şifresi | Yöntem | Beklenen sonuç |
|---|--------------|--------|----------------|
| 1 | `ab` | Brute-force (a-z, maks 4) | Hızlıca bulunur |
| 2 | `123456` | Dictionary | Anında bulunur (listede var) |
| 3 | `zzzz9` | Dictionary | Bulunamaz (listede yok) |
| 4 | `99` | Brute-force (sadece rakam, maks 3) | Hızlıca bulunur |
