from PIL import Image
from PIL import ExifTags

fotograf_yolu = "test_resmi.jpg"

try:
    img = Image.open(fotograf_yolu)
    ham_exif_verisi = img._getexif()
    
    if ham_exif_verisi is None:
        print("❌ Bu fotoğrafın içinde hiçbir EXIF (metadata) verisi bulunamadı! Başka bir fotoğrafla dene.")
    else:
        print("--- 📸 FOTOĞRAF ANALİZ EDİLİYOR --- \n")
        
        # Fotoğrafta ne bulursa ekrana yazdırsın diye sınırlamayı kaldırdık:
        for anahtar, deger in ham_exif_verisi.items():
            anlamli_isim = ExifTags.TAGS.get(anahtar, anahtar)
            print(f"👉 {anlamli_isim}: {deger}")

except FileNotFoundError:
    print(f"Hata: '{fotograf_yolu}' adında bir dosya bulunamadı! Lütfen klasöre bir fotoğraf ekleyin.")