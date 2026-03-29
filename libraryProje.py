# KÜTÜPHANE PROJESİ

# Kütüphane projesi, kullanıcıların kitap ekleyebileceği, kitapları listeleyebileceği ve kitapları arayabileceği bir uygulamadır. Kullanıcılar ayrıca kitapları ödünç alabilir ve iade edebilirler.

# kütüphanedeki kitaplar
# amaç : liste tanımı+liste ile çalışma
kitaplar=["1984","Sefiller","Suç ve Ceza","Kürk Mantolu Madonna"]
print(kitaplar)

kitaplar.append("Simyacı") # kitap ekleme
kitaplar.remove("1984") # kitap silme
print(kitaplar)

# liste metotlarını görelim
print(len(kitaplar)) # kitap sayısı
print(kitaplar[0]) # ilk kitabı yazdırma
print(kitaplar[-1]) # son kitabı yazdırma
print(kitaplar[1:3]) # 1. ve 2. kitabı yazdırma
print(kitaplar[:2]) # ilk iki kitabı yazdırma
print(kitaplar[2:]) # 2. kitaptan son kitaba kadar yazdırma

# değiştirilemeyen veri: tuple
kitap_bilgisi="Suç ve Ceza","Dostoyevski","1866"
print(kitap_bilgisi)

# tuple içindeki verilere index ile erişim

print(kitap_bilgisi[0]) # kitap adı
print(kitap_bilgisi[1]) # yazar adı
print(kitap_bilgisi[2]) # yayın yılı


# set : tekrar etmeyen veri yapısı
kategoriler={"Roman","Klasik","Felsefe","Roman"} 

# tekrar eden "Roman" kategorisi sadece bir kez eklenir

print(kategoriler) # {'Roman', 'Klasik', 'Felsefe'}

# set union (birleştirme)

yeni_kategoriler={"Psikoloji","Klasik"}
tum_kategoriler=kategoriler.union(yeni_kategoriler)
print(tum_kategoriler) 
# {'Roman', 'Klasik', 'Felsefe', 'Psikoloji'}

# set intersection (kesişim)
ortak_kategoriler=kategoriler.intersection(yeni_kategoriler)
print(ortak_kategoriler) 
# {'Klasik'}

# set difference (fark)- symettric difference (simetrik fark)

fark=kategoriler.difference(yeni_kategoriler)
print(fark) 
# {'Roman', 'Felsefe'}

simetrik_fark=kategoriler.symmetric_difference(yeni_kategoriler)
print(simetrik_fark)


# dictionary : key-value (anahtar-değer) çiftlerinden oluşan veri yapısını öğrenmek 

kitap_yazar={"1984":"George Orwell","Sefiller":"Victor Hugo","Suç ve Ceza":"Dostoyevski"}
print(kitap_yazar)

# dictionary ile çalışmak

# tek bir kitabın yazarını yazdır
print(kitap_yazar["1984"]) # George Orwell
# yeni bir kitap ekle
kitap_yazar["Simyacı"]="Paulo Coelho"
print(kitap_yazar)
# bir kitabı sil
del kitap_yazar["Sefiller"]
print(kitap_yazar)

#  ADIM 10 — PROJE TAMAMLAMA GÖREVİ (SEN YAP)
# Listeye 2 yeni kitap ekle
kitaplar.append("Araba Sevdası")
kitaplar.append("Sinekli Bakkal")
print(kitaplar)

# Set içine yeni kategoriler ekle
kategoriler.update(["Macera","Tarih"])
print(kategoriler)

# Dictionary’ye en az 1 kitap – yazar ekle
kitap_yazar["Araba Sevdası"]="Recaizade Mahmut Ekrem"
print(kitap_yazar)

# Tuple olarak bir kitap bilgisi daha oluştur
kitap_bilgisi2="Sinekli Bakkal","Halide Edip Adıvar","1936"
print(kitap_bilgisi2)