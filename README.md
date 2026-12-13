# BLM101_26360859309_HiraNurAlan
BTÜ BLM101 Dönem Projesi - Karakter Temsili ve Metin Gizleme (ASCII Tablosu &amp; Sezar Şifreleme
# BLM101 Dönem Projesi: Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)

## Öğrenci Bilgileri
* **Ad Soyad:** Hira Nur Alan
* **Öğrenci Numarası:** 26360859309
* **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
* **Proje Konusu:** 5. Proje - Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)

## Proje Açıklaması
Bu proje, metinlerin bilgisayar belleğinde sayısal (onluk ve ikilik tabanda ASCII) olarak nasıl temsil edildiğini gösteren ve klasik Sezar (karakter kaydırma) algoritması ile metin şifreleme/çözme işlemleri yapan modüler bir Python konsol uygulamasıdır. Program; boşluk, rakam ve noktalama işaretlerini bozmadan korurken yalnızca alfabedeki harfleri belirlenen anahtar değerine göre kaydırır.

## Kurulum ve Çalıştırma
* **Gereken Python Sürümü:** Python 3.x (Standart kütüphane yeterlidir, ek paket kurulumu gerekmez.)
* **Çalıştırma Adımları:**
  1. Repoyu bilgisayarınıza indirin veya klonlayın.
  2. Terminal/komut istemini proje ana dizininde açın.
  3. Aşağıdaki komutu çalıştırın:
     ```bash
     python src/ascii_sezar.py
     ```

## Proje ve Algoritma Açıklaması
Uygulama modüler yapıda üç ana fonksiyondan ve bir menü döngüsünden oluşur:

* **`ascii_tablosu_goster(metin)`:** Metindeki her karakteri tek tek gezer; `ord()` fonksiyonu ile onluk (decimal) ASCII kodunu, `format(deger, '08b')` ile 8-bit ikilik (binary) karşılığını hesaplar ve okunaklı bir tablo halinde ekrana yazdırır.
* **`sezar_islem(metin, anahtar, mod)`:** Modüler aritmetik kullanarak Sezar şifreleme ve çözme işlemlerini gerçekleştirir. `mod == "coz"` olduğunda anahtarın işaretini tersine çevirir. Büyük harfler (`A-Z`) ve küçük harfler (`a-z`) için alfabe başlangıç kodu (`ord('A')` veya `ord('a')`) üzerinden `(ord(karakter) - baslangic + anahtar) % 26` formülüyle yeni konumu bulur ve `chr()` ile yeni karaktere dönüştürür. Harf dışındaki karakterler (boşluk, noktalama, rakam vb.) olduğu gibi korunur.
* **`ana_menu()`:** Kullanıcıya `1 - Metnin ASCII Değerlerini Göster`, `2 - Metni Şifrele`, `3 - Şifreli Metni Çöz` ve `0 - Çıkış` seçeneklerini sunar; geçersiz girişleri ve sayısal olmayan anahtar hatalarını kontrol ederek ilgili fonksiyonları çağırır.
