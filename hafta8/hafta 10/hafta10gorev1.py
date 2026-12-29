def iki_kat(sayi):
    return sayi * 2

print(iki_kat(10))

print(iki_kat(100) + iki_kat(50))


# GÖREV 1 | Gemi Hasar Aldı (10 dk)

# İstenen: hasar_al fonksiyonu oluştur. Zırh ve hasar miktarını alsın, kalan zırhı döndürsün.

# ⭐ Bonus – Zırh Negatif Olmasın


def hasar_al(zirh, hasar):
    
    
    return zirh-hasar
print(hasar_al(int,input("zırh değeri ve hasar mikterını kullanıcıdan al")))




# GÖREV 2 | Onarım Robotu (15 dk)

# İstenen: zirh_onar fonksiyonu oluştur. Geminin zırhını verilen miktarda artır. Maksimum zırh 100 olsun.

def zirh_onar(zirh,onar):
geminin zirhi=50
zirh arttır=50
return zirh+zirh,arttir






# GÖREV 3 | Onarım Kaç Kredi? (10 dk)

# İstenen: Bir zırh puanını onarmak a. Eksik zırh miktarına göre maliyet hesaplayan bir fonksiyon oluştur.

# ⭐ Bonus – Tam Zırh
# Zırh zaten 100 ise onarım maliyeti 0 olsun.

def onarim_maliyet(zirh):
    if zirh >= 100:
        return 0
    
    return (100 - zirh) * 2

print("Onarım bedeli:", onarim_maliyet(70))
print("Onarım bedeli:", onarim_maliyet(50))
print("Onarım bedeli:", onarim_maliyet(100))



# GÖREV 2 | Mini Proje: Uzay Bakım Terminali (15 dk)

# İstenen: Geminin mevcut zırhını ve onarım maliyetini göster. Yeterli kredi varsa oyuncu gemisini tamir edebilsin.

# Önceki görevdeki fonksiyon kullanılacak.

def mevcutzirh_onarimmaliyet(mecutzirh,maliyet):
    mevcutzirh=100
    o.maliyet=2
    kredi=10
    peint("onarım bedeli ",onarım_maliyeti(0))