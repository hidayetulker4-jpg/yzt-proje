import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Dosyaları oku
df = pd.read_csv('basket_details.csv')
df2 = pd.read_csv('customer_details.csv')

print(df.head())          
"\n---veri tipleri ve eksik deger kontrolu (df.info())---"
print(df.info())
"\n---dataframe boyutu (df.shape)---"
print(f"satır sayısı:(df.shape[0]), sütun sayısı:(df.shape[1])")
"\n--- eksik değerlerin sayısı (df.isnull().sum())---"
print(df.isnull().sum())
"\n--- eksik değerlerin yüzde olarak dağılımı---"
eksik_yuzde= (df.isnull().sum())/(len(df))*100
print(eksik_yuzde)

# Tarih sütununun 'datetime' formatına dönüştürülmesi
tarih_sutunun_adı= 'basket date'
df['basket_date'] = pd.to_datetime(df['basket_date'])
print(f"\n'(tarih_sutunu-adı)'sütunu 'datetime' formatına dönüştürüldü.")
print("\n--- sayısal verilerin temel istatistikleri (df.describe())---")
sepet_sayım_sutunu = 'basket_count'
toplam_sepet_sayısı = df[sepet_sayım_sutunu].sum()
ortalama_sepet_sayısı = df[sepet_sayım_sutunu].mean()

print(f"\nToplam sepet sayımı: {toplam_sepet_sayısı}")
print(f"Ortalama sepet sayım değeri: {ortalama_sepet_sayısı:.2f}")

# Miktara göre en çok satılan 5 ürün kategorisi
en_cok_satilan_kategori=df.groupby('product_id')['basket_count'].sum().nlargest(5)
print("\n--- miktara göre en çok satılan 5 ürün kategorisi---")
print('en_cok_satilan_kategori')
en_cok_gelir_getiren_kategori=df.groupby('product_id')['basket_count'].sum().nlargest(5)
print("\n--- gelire göre en çok satılan 5 ürün kategorisi---")

# --- 1.1. Zaman Serisi Analizi ve Grafik ---
tarih_sutunu = 'basket_date' 
satis_sutunu = 'basket_count'
if tarih_sutunu in df.columns:
   df['Year'] = df[tarih_sutunu].dt.year 
   df['Month'] = df[tarih_sutunu].dt.month 
   aylik_satislar = df.groupby(['Year', 'Month'])[satis_sutunu].sum() 
   print("\n--- Aylık Toplam Satış Trendi ---") 
   print(aylik_satislar) 


   plt.figure(figsize=(12, 6))
   aylik_satislar.plot(kind='line', marker='o', color='skyblue') 
   plt.title('Aylık Toplam Satış Trendi (Gelir)') 
   plt.xlabel('Yıl ve Ay') 
   plt.ylabel('Toplam Satış Miktarı (Gelir)') 
   plt.grid(True) 
   plt.xticks(rotation=45) 
   plt.tight_layout() 
   print("\nGrafik 'aylik_satis_trendi.png' olarak kaydediliyor...")
   plt.savefig('aylik_satis_trendi.png')
       # plt.show() # Betik (script) modunda show() yerine savefig() kullanmak daha iyidir.
       
else: 
    print(f"\nUYARI: '{tarih_sutunu}' sütunu bulunmadığından zaman analizi atlandı.")

 # --- 2. Müşteri Veri Temizliği (df2) ---
print("\n--- 2. Müşteri Veri Temizliği (customer_details.csv) ---")
    
    # 'customer_age' sütunundaki '123.0' gibi anormal değerleri temizleyelim (dosya snippet'ında görüldü)
print(f"Temizlemeden önce Yaş (Min/Max): {df2['customer_age'].min()} / {df2['customer_age'].max()}")
    
    # 18 yaş altı ve 90 yaş üstü gibi mantıksız yaşları ve 123 gibi özel değerleri NaN yapalım
age_filter = (df2['customer_age'] < 18) | (df2['customer_age'] > 90) | (df2['customer_age'] == 123.0)
df2.loc[age_filter, 'customer_age'] = np.nan
    
print(f"Temizledikten sonra (NaN hariç) Yaş (Min/Max): {df2['customer_age'].min()} / {df2['customer_age'].max()}")
    
   

    # En çok satış yapan 5 ürünü görselleştirme
plt.figure(figsize=(10, 5))
    # product_id'yi string'e çevirerek kategorik olarak gösterelim
sns.barplot(x=en_cok_satilan_kategori.index.astype(str), y=en_cok_satilan_kategori.values, palette='viridis')
plt.title('En Çok Satılan 5 Ürün (ID)')
plt.xlabel('Ürün ID (product_id)')
plt.ylabel('Toplam Satış Miktarı')
plt.xticks(rotation=45)
plt.tight_layout()
print("\nGrafik 'en_cok_satilan_urunler.png' olarak kaydediliyor...")    
plt.savefig('en_cok_satilan_urunler.png')
    # plt.show()

    # Müşteri Yaş Dağılımı (Histogram)
plt.figure(figsize=(10, 6))
sns.histplot(df2['customer_age'].dropna(), bins=30, kde=True, color='blue')    
plt.title('Müşteri Yaş Dağılımı (Temizlenmiş Veri)')
plt.xlabel('Yaş (customer_age)')
plt.ylabel('Müşteri Sayısı')
plt.grid(True)
plt.tight_layout()
print("\nGrafik 'musteri_yas_dagilimi.png' olarak kaydediliyor...")
plt.savefig('musteri_yas_dagilimi.png')
    # plt.show()


print("\n--- ANALİZ TAMAMLANDI ---")
print("Oluşturulan grafikler şu dosyalara kaydedildi:")
print("1. aylik_satis_trendi.png")
print("2. en_cok_satilan_urunler.png")
print("3. musteri_yas_dagilimi.png")
print("4. cinsiyete_gore_satis_pie.png")
print("5. musteri_sadakat_dagilimi.png")

