import os
from datetime import datetime

def klasor_olustur():
    
    if not os.path.exists("Bordrolar"):
        os.makedirs("Bordrolar")

def bordro_olustur(ad_soyad, brut_maas):
   
    SGK_ORANI = 0.14
    ISS_ORANI = 0.01
    GELIR_VERGISI_ORANI = 0.15  
    DAMGA_VERGISI_ORANI = 0.00759

    
    sgk_kesintisi = brut_maas * SGK_ORANI
    iss_kesintisi = brut_maas * ISS_ORANI
    
    vergi_matrahi = brut_maas - (sgk_kesintisi + iss_kesintisi)
    gelir_vergisi = vergi_matrahi * GELIR_VERGISI_ORANI
    damga_vergisi = brut_maas * DAMGA_VERGISI_ORANI
    
    toplam_kesinti = sgk_kesintisi + iss_kesintisi + gelir_vergisi + damga_vergisi
    net_maas = brut_maas - toplam_kesinti

   
    tarih = datetime.now().strftime("%d-%m-%Y %H:%M")
    dosya_tarihi = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

   
    
    bordro_metni = (
        f"+" + "-"*40 + "+\n"
        f"|          MAAŞ BORDROSU HESABI          |\n"
        f"+" + "-"*40 + "+\n"
        f"| Tarih         : {tarih:<23}|\n"
        f"| Adı Soyadı    : {ad_soyad:<23}|\n"
        f"+" + "-"*40 + "+\n"
        f"| GELİRLER                               |\n"
        f"| Brüt Maaş     : {brut_maas:>18.2f} TL |\n"
        f"+" + "-"*40 + "+\n"
        f"| KESİNTİLER                             |\n"
        f"| SGK Primi     : {sgk_kesintisi:>18.2f} TL |\n"
        f"| İşsizlik Sig. : {iss_kesintisi:>18.2f} TL |\n"
        f"| Gelir Vergisi : {gelir_vergisi:>18.2f} TL |\n"
        f"| Damga Vergisi : {damga_vergisi:>18.2f} TL |\n"
        f"+" + "-"*40 + "+\n"
        f"| Toplam Kesinti: {toplam_kesinti:>18.2f} TL |\n"
        f"+" + "-"*40 + "+\n"
        f"| NET ÖDENECEK  : {net_maas:>18.2f} TL |\n"
        f"+" + "-"*40 + "+"
    )

    
    print("\n" + bordro_metni + "\n")

   
    klasor_olustur()
    
    temiz_ad = ad_soyad.replace(" ", "_")
    dosya_adi = f"Bordrolar/Bordro_{temiz_ad}_{dosya_tarihi}.txt"
    
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        dosya.write(bordro_metni)
    
    print(f"✅ Başarılı! Sonuç '{dosya_adi}' dosyasına kaydedildi.")

def main():
    while True:
        print("\n--- MAAŞ BORDROSU HESABI ---")
        giris_ad = input("Personel Adı Soyadı (Çıkış için 'q'): ")
        
        if giris_ad.lower() == 'q':
            print("Sistemden çıkılıyor...")
            break
            
        try:
            giris_brut = float(input("Brüt Maaş Tutarı (TL): "))
            if giris_brut < 0:
                print("⚠️ Hata: Maaş sıfırdan küçük olamaz!")
                continue
                
            bordro_olustur(giris_ad, giris_brut)
            
        except ValueError:
            print("⚠️ Hata: Lütfen maaş kısmına sadece sayı giriniz.")

if __name__ == "__main__":
    main()