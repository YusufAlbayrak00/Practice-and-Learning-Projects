with open('DATA/bakiye.txt', 'r') as dosya:
    bakiye_satırları = dosya.readlines()
    if bakiye_satırları:
        bakiye = float(bakiye_satırları[-1].strip())
    else:  
        bakiye = 0

with open('DATA/kredi borcu.txt', 'r') as dosya:
    kredi_satırları = dosya.readlines()
    if kredi_satırları:
        kredi_borcu = sum(float(satır.strip()) for satır in kredi_satırları)
    else:
        kredi_borcu = 0


kredi_tutar=0
şifre=2929
giriş_hakkı=3
print('\n''+-+-+-+-+-+-+-+ ATM SİSTEMİNE HOŞGELDİNİZ +-+-+-+-+-+-+-+''\n' )
while True:
    print
    giriş_şifre=int(input('Lütfen şifrenizi giriniz: '))
    if giriş_şifre==şifre:
        print('Şifre doğru, ATM ye hoşgeldiniz!')
        break
    else:
        giriş_hakkı -=1
        print(f'Yanlış şifre! Kalan giriş hakkınız: {giriş_hakkı}')
        if giriş_hakkı==0:
            print('Giriş hakkınız kalmadı, kartınız bloke olmuştur. Lütfen bankanızla iletişime geçiniz.')
            exit()
      
      
işlem=input(f'''
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |    ATM YE HOŞGELDİNİZ!  |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  1- BAKİYE SORGULAMA    |   
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  2- PARA YATIRMA        |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  3- PARA ÇEKME          |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  4- KREDİ ÇEKME         |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  5- KREDİ BORCU         |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  6- HESAP HAREKETLERİ   |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  7- KREDİ BORCU ÖDEME   |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  8- ÇIKIŞ YAP           |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         
             ''')
while işlem != '8':
   
    if işlem =='1':
        print(f'Bakiyeniz {bakiye} TL dir.')
    elif işlem == '2':
        

        yatırılacak_tutar=int(input('Yatırmak istediğiniz tutarı giriniz: '))
                  
        bakiye += yatırılacak_tutar
        with open('DATA/bakiye.txt', 'a') as dosya:
            dosya.write(f'{bakiye}\n')
        print(f'Yeni bakiyeniz {bakiye} TL dir.')
    elif işlem =='3':
        if bakiye ==0:
            print('HESABINIZDA PARA YOKTUR! LÜTFEN PARA YATIRINIZ.')
            işlem=input(f'''
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |    ATM YE HOŞGELDİNİZ!  |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  1- BAKİYE SORGULAMA    |   
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  2- PARA YATIRMA        |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  3- PARA ÇEKME          |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  4- KREDİ ÇEKME         |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  5- KREDİ BORCU         |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  6- HESAP HAREKETLERİ   |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  7- KREDİ BORCU ÖDEME   |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  8- ÇIKIŞ YAP           |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         
             ''')
            continue
        çekilecek_tutar=int(input('Çekmek istediğiniz tutarı giriniz: '))
        if çekilecek_tutar > bakiye:
            print('Yetersiz bakiye!')
        
        else:
            bakiye -= çekilecek_tutar
            with open('DATA/bakiye.txt', 'a') as dosya:
                dosya.write(f'{bakiye}\n')  
            print(f'Yeni bakiyeniz {bakiye} TL dir.')
    elif işlem =='4':
        print('Kredi faiz oranı 0.9 dur.')
        kredi_tutar=float(input('Çekmek istediğiniz kredi tutarını giriniz: '))
        bakiye += kredi_tutar
        kredi_borcu = kredi_tutar + (kredi_tutar * 0.9)
        with open('DATA/kredi borcu.txt', 'a') as dosya:
            dosya.write(f'{kredi_borcu}\n')
        with open('DATA/bakiye.txt', 'a') as dosya:
            dosya.write(f'{bakiye}\n')            
        print(f'Yeni bakiyeniz {bakiye} TL dir.')
    elif işlem =='5':
        with open('DATA/kredi borcu.txt', 'r') as dosya:
            kredi_satırları = dosya.readlines()
            toplam_kredi_borcu = sum(float(satır.strip()) for satır in kredi_satırları)
        print(f'Toplam kredi borcunuz {toplam_kredi_borcu} TL dir.')
        
    elif işlem =='6':
        print('Hesap hareketleri:')
        with open('DATA/bakiye.txt', 'r') as dosya:
            bakiye_satırları = dosya.readlines()
            for satır in bakiye_satırları:
                print(satır.strip())
    elif işlem =='7':
        with open('DATA/kredi borcu.txt', 'r') as dosya:
            kredi_satırları = dosya.readlines()
            toplam_kredi_borcu = sum(float(satır.strip()) for satır in kredi_satırları)
        if toplam_kredi_borcu ==0:
            print('Ödenecek kredi borcunuz bulunmamaktadır.')
            işlem=input(f'''
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |    ATM YE HOŞGELDİNİZ!  |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  1- BAKİYE SORGULAMA    |   
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  2- PARA YATIRMA        |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  3- PARA ÇEKME          |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  4- KREDİ ÇEKME         |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  5- KREDİ BORCU         |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  6- HESAP HAREKETLERİ   |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  7- KREDİ BORCU ÖDEME   |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  8- ÇIKIŞ YAP           |
          +-+-+-+-+-+-+-+-+-+-+-+-+        
             ''')
            continue
        print(f'Toplam kredi borcunuz {toplam_kredi_borcu} TL dir.')
        ödeme_tutar=float(input('Ödemek istediğiniz tutarı giriniz: '))
        if ödeme_tutar > toplam_kredi_borcu:
            print('Ödeme tutarı toplam kredi borcundan fazla olamaz!')
        elif ödeme_tutar > bakiye:
            print('Yetersiz bakiye!')
        
        else:
            toplam_kredi_borcu -= ödeme_tutar
            bakiye -= ödeme_tutar
            with open('DATA/bakiye.txt', 'a') as dosya:
                dosya.write(f'{bakiye}\n')
            with open('DATA/kredi borcu.txt', 'w') as dosya:
                if toplam_kredi_borcu > 0:
                    dosya.write(f'{toplam_kredi_borcu}\n')
                    
            print(f'Kredi borcunuzdan {ödeme_tutar} TL ödendi. Kalan kredi borcunuz {toplam_kredi_borcu} TL dir.')
            print(f'Yeni bakiyeniz {bakiye} TL dir.')
    else:
        print('Geçersiz işlem! Lütfen tekrar deneyiniz.')
    işlem=input(f'''
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |    ATM YE HOŞGELDİNİZ!  |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  1- BAKİYE SORGULAMA    |   
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  2- PARA YATIRMA        |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  3- PARA ÇEKME          |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  4- KREDİ ÇEKME         |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  5- KREDİ BORCU         |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  6- HESAP HAREKETLERİ   |
          +-+-+-+-+-+-+-+-+-+-+-+-+
         |  7- KREDİ BORCU ÖDEME   |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         |  8- ÇIKIŞ YAP           |
          +-+-+-+-+-+-+-+-+-+-+-+-+ 
         
             ''')
    

print('ATM den çıkış yapılıyor. İyi günler dileriz!')
