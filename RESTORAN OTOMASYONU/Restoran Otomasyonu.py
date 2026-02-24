'''Bu kod bir restoran otomasyonu icin yazilmistir. 
   Musterilerin siparislerini almak, masalarin durumunu kontrol etmek, hesap kesmek ve yonetici islemlerini yapmak icin kullanilir.
   Program, kullanici dostu bir arayuzle menuyu gosterir, siparis alir, masalari kontrol eder , hesap keser ve fiş olusturur.
   Yonetici modunda ise gun sonu raporu goruntuleme, yeni urun ekleme, urun silme ve duzenleme gibi islemler yapilabilir.
   Bu programı ögrendiğim python bilgilerimi pekiştirmek ve uygulamak icin yazdim. '''




import datetime

menu = {
    "1": {"ad": "Adana Kebap", "fiyat": 250},
    "2": {"ad": "Urfa Kebap", "fiyat": 240},
    "3": {"ad": "Lahmacun", "fiyat": 80},
    "4": {"ad": "Mevsim Salata", "fiyat": 60},
    "5": {"ad": "Ayran", "fiyat": 30},
    "6": {"ad": "Kola", "fiyat": 40},
    "7": {"ad": "Kunefe", "fiyat": 120}
}

masalar = {}
for i in range(1, 11):
    masalar[i] = []
    
kasa = 0 
satis_gecmisi = []



def menuyu_yazdir():
    print("\n┌──────────────────────────────────┐")
    print("│          RESTORAN MENUSU         │")
    print("├──────┬───────────────────────────┤")
    for kod, urun in menu.items():
        print(f"│ [{kod:<2}] │ {urun['ad']:<16} : {urun['fiyat']:>4} TL│")
    print("└──────┴───────────────────────────┘")


def siparis_al():
    try:
        print("\n┌──────────────────────────────────┐")
        print("│           SIPARIS GIRISI         │")
        print("└──────────────────────────────────┘")
        masa_no = int(input("Hangi masaya siparis girilecek? (1-10): "))
        if masa_no not in masalar:
            print("Hata: Boyle bir masa yok!")
            return

        menuyu_yazdir()
        urun_kodu = input("Urun kodunu giriniz (Iptal icin 0): ")
        
        if urun_kodu == "0":
            print("Islem iptal edildi.")
            return
            
        if urun_kodu in menu:
            adet = int(input("Kac adet istiyorsunuz?: "))
            for i in range(adet):
                masalar[masa_no].append(menu[urun_kodu])
            print(f"\nBasarili: Masa {masa_no} siparisi eklendi.")
        else:
            print("Hata: Yanlis urun kodu girdiniz.")
            
    except ValueError:
        print("Lutfen sadece rakam giriniz!")


def masa_kontrol():
    try:
        masa_no = int(input("\nHangi masaya bakmak istiyorsunuz? (1-10): "))
        if masa_no not in masalar:
            print("Hata: Masa bulunamadi.")
            return

        siparisler = masalar[masa_no]
        if len(siparisler) == 0:
            print(f"Masa {masa_no} su an bos.")
        else:
            print(f"\n┌──────────────────────────────────┐")
            print(f"│       MASA {masa_no:<2} SIPARISLERI        │")
            print(f"├──────────────────────────────────┤")
            toplam_hesap = 0
            for urun in siparisler:
                print(f"│ {urun['ad']:<20} : {urun['fiyat']:>4} TL │")
                toplam_hesap += urun['fiyat']
            print(f"├──────────────────────────────────┤")
            print(f"│ ARA TOPLAM           : {toplam_hesap:>4} TL │")
            print(f"└──────────────────────────────────┘")
            
    except ValueError:
        print("Lutfen sadece rakam giriniz!")


def hesap_ode():
    global kasa, satis_gecmisi
    
    try:
        masa_no = int(input("\nHesabi odenecek masa no (1-10): "))
        if masa_no not in masalar:
            print("Hata: Masa bulunamadi.")
            return

        siparisler = masalar[masa_no]
        if len(siparisler) == 0:
            print("Bu masa zaten bos, hesap kesilemez.")
            return

        toplam_hesap = 0
        for urun in siparisler:
            toplam_hesap += urun['fiyat']
        
        kasa += toplam_hesap
        saat = datetime.datetime.now().strftime("%H:%M")
        satis_gecmisi.append({"masa": masa_no, "saat": saat, "tutar": toplam_hesap})

        zaman = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
        dosya_adi = f"Masa_{masa_no}_Fis.txt"
        
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write("╔════════════════════════════════╗\n")
            dosya.write("║          RESTORAN FISI         ║\n")
            dosya.write("╠════════════════════════════════╣\n")
            dosya.write(f"║ Tarih: {zaman:<23} ║\n")
            dosya.write(f"║ Masa : {masa_no:<23} ║\n")
            dosya.write("╟────────────────────────────────╢\n")
            for urun in siparisler:
                dosya.write(f"║ {urun['ad']:<20} {urun['fiyat']:>4} TL   ║\n")
            dosya.write("╟────────────────────────────────╢\n")
            dosya.write(f"║ TOPLAM               : {toplam_hesap:>4} TL ║\n")
            dosya.write("╚════════════════════════════════╝\n")
            dosya.write("         Tesekkur ederiz!         \n")

        print(f"\nHesap alindi. Toplam: {toplam_hesap} TL")
        print(f"Fis olusturuldu -> {dosya_adi}")
        
        masalar[masa_no] = []
        
    except ValueError:
        print("Lutfen sadece rakam giriniz!")


def yonetici():
    print("""\n┌──────────────────────────────────┐
               │          YONETICI GIRISI         │
               └──────────────────────────────────┘""")
    sifre = input("Yonetici Sifresi: ")
    if sifre != "admin123":
        print("Yanlis sifre!")
        return

    while True:
        print("""\n╔════════════════════════════════╗
                   ║         YONETICI MENUSU        ║
                   ╠════════════════════════════════╣
                   ║ 1 - Gun Sonu Raporu (Ciro)     ║
                   ║ 2 - Yeni Urun Ekle             ║
                   ║ 3 - Urun Sil                   ║
                   ║ 4 - Urun Duzenle (Degistir)    ║
                   ║ 5 - Cikis                      ║
                   ╚════════════════════════════════╝""")
        
        secim = input("Seciminiz: ")

        if secim == "1":
            print("\n┌──────────────────────────────────┐")
            print("│         GUN SONU RAPORU          │")
            print("├──────┬───────┬───────────────────┤")
            print("│ MASA │ SAAT  │ ALINAN UCRET      │")
            print("├──────┼───────┼───────────────────┤")
            
            if len(satis_gecmisi) == 0:
                print("│ Henuz hicbir masa hesap odemedi. │")
            else:
                for satis in satis_gecmisi:
                    print(f"│ {satis['masa']:<4} │ {satis['saat']} │ {satis['tutar']:>14} TL │")
                    
            print("├──────┴───────┴───────────────────┤")
            print(f"│ TOPLAM KASA  : {kasa:>14} TL │")
            print("└──────────────────────────────────┘")
        
        elif secim == "2":
            menuyu_yazdir()
            ad = input("Eklenecek urunun adi: ")
            try:
                fiyat = int(input("Urunun fiyati: "))
                yeni_kod = str(max([int(k) for k in menu.keys()] + [0]) + 1)
                menu[yeni_kod] = {"ad": ad, "fiyat": fiyat}
                print("\nUrun basariyla eklendi!")
            except ValueError:
                print("\nLutfen fiyata sayi giriniz!")

        elif secim == "3":
            menuyu_yazdir()
            kod = input("Silinecek urunun kodu: ")
            if kod in menu:
                silinen = menu.pop(kod)
                print(f"\n{silinen['ad']} menuden silindi.")
            else:
                print("\nHatali kod girdiniz.")
                
        elif secim == "4":
            menuyu_yazdir()
            kod = input("Duzenlemek istediginiz urunun kodu: ")
            if kod in menu:
                print(f"\nSecilen Urun: {menu[kod]['ad']} - {menu[kod]['fiyat']} TL")
                yeni_ad = input("Urunun yeni adi: ")
                try:
                    yeni_fiyat = int(input("Urunun yeni fiyati: "))
                    menu[kod]["ad"] = yeni_ad
                    menu[kod]["fiyat"] = yeni_fiyat
                    print("\nUrun basariyla guncellendi!")
                except ValueError:
                    print("\nLutfen fiyata sayi giriniz!")
            else:
                print("\nHatali kod girdiniz.")
        
        elif secim == "5":
            print("\nYonetici modundan cikiliyor...")
            break
        else:
            print("\nHatali secim!")

# --- ANA PROGRAM DONGUSU ---

while True:
    print("""\n╔════════════════════════════════╗
               ║       RESTORAN OTOMASYONU      ║
               ╠════════════════════════════════╣
               ║ 1 - Menuyu Goster              ║
               ║ 2 - Siparis Gir                ║
               ║ 3 - Masa Durumu                ║
               ║ 4 - Hesap Kes ve Fis Yazdir    ║
               ║ 0 - Programi Kapat             ║
               ║ 5 - Yonetici Girisi            ║
               ╚════════════════════════════════╝""")
    
    islem = input("Yapmak istediginiz islem: ")

    if islem == "1":
        menuyu_yazdir()
    elif islem == "2":
        siparis_al()
    elif islem == "3":
        masa_kontrol()
    elif islem == "4":
        hesap_ode()
    elif islem == "5":
        yonetici()
    elif islem == "0":
        print("\nProgram Kapaniyor. Iyi gunler!")
        break
    else:
        print("\nLutfen gecerli bir tusa basiniz!")