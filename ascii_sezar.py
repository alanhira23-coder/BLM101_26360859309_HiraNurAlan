# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# Konu: 5. Grup - Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)

def ascii_tablosu_goster(metin):
    """
    Kullanıcının girdiği metindeki her bir karakterin
    onluk (decimal) ve 8-bit ikilik (binary) ASCII karşılıklarını tablo halinde yazdırır.
    """
    print("\n" + "-" * 45)
    print(f"{'Karakter':<12} | {'Onluk (Dec)':<14} | {'İkilik (Bin)':<12}")
    print("-" * 45)

    for karakter in metin:
        # ord() fonksiyonu karakterin ASCII (Unicode) sayısal değerini döndürür
        onluk_deger = ord(karakter)
        
        # format(sayi, '08b') ifadesi sayıyı başında sıfırlar olacak şekilde 8-bit ikilik tabana çevirir
        ikilik_deger = format(onluk_deger, '08b')
        
        # Boşluk karakterinin tabloda net görünmesi için özel etiketleme yapılır
        gorunen_karakter = "' ' (Boşluk)" if karakter == " " else f"'{karakter}'"
        
        print(f"{gorunen_karakter:<12} | {onluk_deger:<14} | {ikilik_deger:<12}")
    print("-" * 45 + "\n")


def sezar_islem(metin, anahtar, mod="sifrele"):
    """
    Verilen metni modüler aritmetik kullanarak Sezar algoritmasıyla şifreler veya çözer.
    Yalnızca İngilizce alfabedeki büyük (A-Z) ve küçük (a-z) harfleri kaydırır;
    boşluk, rakam ve noktalama işaretlerini olduğu gibi korur.
    """
    sonuc = ""
    
    # Çözme işleminde kaydırma yönü tersine çevrilir
    if mod == "coz":
        anahtar = -anahtar

    for karakter in metin:
        # Büyük harf kontrolü (ASCII 65 'A' - 90 'Z')
        if 'A' <= karakter <= 'Z':
            baslangic = ord('A')
            # Karakterin alfabedeki 0-25 arası konumu bulunur, anahtar eklenir ve mod 26 alınır
            yeni_konum = (ord(karakter) - baslangic + anahtar) % 26
            sonuc += chr(baslangic + yeni_konum)
            
        # Küçük harf kontrolü (ASCII 97 'a' - 122 'z')
        elif 'a' <= karakter <= 'z':
            baslangic = ord('a')
            yeni_konum = (ord(karakter) - baslangic + anahtar) % 26
            sonuc += chr(baslangic + yeni_konum)
            
        # Harf dışındaki karakterler (boşluk, noktalama, rakam vb.) değiştirilmeden eklenir
        else:
            sonuc += karakter

    return sonuc


def ana_menu():
    """
    Kullanıcıya seçenekleri sunan ve program akışını yöneten ana kontrol döngüsü.
    """
    while True:
        print("=== ASCII Dönüştürücü ve Sezar Şifreleme Konsolu ===")
        print("1 - Metnin ASCII Değerlerini Göster")
        print("2 - Metni Şifrele (Sezar)")
        print("3 - Şifreli Metni Çöz (Sezar)")
        print("0 - Çıkış")
        
        secim = input("Seçiminiz (0-3): ").strip()

        if secim == "1":
            metin = input("ASCII karşılıkları gösterilecek metni girin: ")
            ascii_tablosu_goster(metin)

        elif secim == "2":
            metin = input("Şifrelenecek metni girin: ")
            try:
                anahtar = int(input("Kaydırma anahtarını (tam sayı, örn: 3) girin: "))
                sifreli_metin = sezar_islem(metin, anahtar, mod="sifrele")
                print(f"\n[+] Şifrelenmiş Metin: {sifreli_metin}\n")
            except ValueError:
                print("\n[!] Hata: Anahtar değeri tam sayı olmalıdır.\n")

        elif secim == "3":
            metin = input("Çözülecek şifreli metni girin: ")
            try:
                anahtar = int(input("Şifrelemede kullanılan anahtarı girin: "))
                cozulmus_metin = sezar_islem(metin, anahtar, mod="coz")
                print(f"\n[+] Çözülmüş Orijinal Metin: {cozulmus_metin}\n")
            except ValueError:
                print("\n[!] Hata: Anahtar değeri tam sayı olmalıdır.\n")

        elif secim == "0":
            print("Programdan çıkılıyor...")
            break
        else:
            print("\n[!] Geçersiz seçim! Lütfen 0 ile 3 arasında bir değer girin.\n")


# Program doğrudan çalıştırıldığında ana menüyü başlatır
if __name__ == "__main__":
    ana_menu()