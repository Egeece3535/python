
# GÖREV 1 | Kalkış İzni

# Süre: 10 dakika
# Zorluk: Kolay

# Öğrenciden istenen: Kullanıcıdan yakıt miktarını al. Yakıt 10 veya üzerindeyse kalkışa izin ver, değilse yakıtın yetersiz olduğunu belirt.

# ⭐ Bonus – Kritik Yakıt Uyarısı

# Yakıt 5'in altındaysa ayrı bir kritik uyarı göste



yakıt = int(input("Yakıt miktarını giriniz: "))
if yakıt >= 10: 
    print("Kalkış yapabilirsiniz")
elif yakıt <= 5:
    print("Kritik yakıt uyarısı:uçuş yamazsınız yakıtınız yetersiz!")
else:
    print("Yakıtınız yetersiz, kalkış yapamazsınız.")