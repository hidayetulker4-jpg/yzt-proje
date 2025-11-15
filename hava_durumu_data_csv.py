import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
plt.style.use('seaborn-v0_8-whitegrid')

# ----------------------------------------------------------------------
# 1.1. Veri Yükleme
# NOT: Lütfen Google Drive dosyasını indirip, çalıştığınız klasöre
# 'istanbul_weather_data.csv' adıyla kaydediniz.
# ----------------------------------------------------------------------
FILE_PATH = 'istanbul_weather_data.csv'

try:
    df = pd.read_csv(FILE_PATH)
except FileNotFoundError:
    print(f"HATA: '{FILE_PATH}' dosyası bulunamadı. Lütfen dosyayı indirin ve doğru isimle kaydedin.")
    exit()

print("✅ Aşama 1 Başladı: Veri Yükleme ve Hazırlık")
print("-" * 50)

# ----------------------------------------------------------------------
# 1.2. Sütun İsimlerini Temizleme ve Tarih Dönüşümü
# Veri setinizdeki tarih sütununun adı 'Date' varsayılmıştır.
# ----------------------------------------------------------------------

# Sütun isimlerindeki gereksiz boşlukları veya özel karakterleri temizleme (gerekliyse)
df.columns = df.columns.str.strip() 

# 'Date' sütununu datetime formatına dönüştür
DATE_COLUMN = 'Date' # Veri setinizdeki tarih sütunu adını buraya yazın!
try:
    df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN])
    
    # Tarih sütununu index olarak ata
    df = df.set_index(DATE_COLUMN)
    
except KeyError:
    print(f"HATA: '{DATE_COLUMN}' adında bir sütun bulunamadı. Lütfen kodda sütun adını güncelleyin.")
    exit()

print(f"İlk 5 Satır:\n{df.head()}")

# ----------------------------------------------------------------------
# 1.3. Eksik Değer Kontrolü ve Basit Doldurma
# Hava durumu verilerinde eksiklikler genellikle aykırı değerlerdir. 
# Bu örnekte, eksik sıcaklık verilerini komşularının ortalamasıyla (interpolate) dolduracağız.
# ----------------------------------------------------------------------

# Numerik sütunları al (Örn: TMAX, TMIN, PRCP)
numeric_cols = df.select_dtypes(include=np.number).columns

print(f"\nEksik Değer Sayıları:\n{df[numeric_cols].isnull().sum()}")

# Eksik değerleri doğrusal interpolasyon ile doldur
df[numeric_cols] = df[numeric_cols].interpolate(method='linear')

print("\nEksik değerler interpolasyon ile dolduruldu.")
print(f"Temizlenmiş Eksik Değer Sayıları:\n{df[numeric_cols].isnull().sum()}")
print("-" * 50)
<hr>

Aşama 2: Keşifsel Veri Analizi (EDA) (Pandas & Numpy)
Bu aşamada veri setinin yapısı incelenir, temel istatistikler hesaplanır ve yeni özellikler (feature engineering) türetilir.

Python

print("✅ Aşama 2 Başladı: Keşifsel Veri Analizi (EDA)")
print("-" * 50)

# Veri setinin genel yapısı
print(f"Toplam Gün Sayısı (Satır): {df.shape[0]}")
print(f"Veri Setinin Başlangıç Tarihi: {df.index.min().date()}")
print(f"Veri Setinin Bitiş Tarihi: {df.index.max().date()}")

# ----------------------------------------------------------------------
# 2.1. Temel İstatistikler
# TMAX ve TMIN sütunları varsayılmıştır.
# ----------------------------------------------------------------------
TMAX_COLUMN = 'TMAX'
TMIN_COLUMN = 'TMIN'

print(f"\nSıcaklık Verilerinin Özet İstatistikleri:\n{df[[TMAX_COLUMN, TMIN_COLUMN]].describe()}")

# ----------------------------------------------------------------------
# 2.2. Yeni Özellik Türetme (Feature Engineering)
# Günlük Sıcaklık Farkı ve Mevsimler
# ----------------------------------------------------------------------

# Günlük Sıcaklık Farkı
df['Temp_Range'] = df[TMAX_COLUMN] - df[TMIN_COLUMN]
print(f"\nOrtalama Günlük Sıcaklık Farkı: {df['Temp_Range'].mean():.2f}")

# Ortalama Sıcaklık
df['TAVG'] = (df[TMAX_COLUMN] + df[TMIN_COLUMN]) / 2

# Ay ve Yıl Özelliklerini Çıkarma
df['Year'] = df.index.year
df['Month'] = df.index.month
df['DayOfYear'] = df.index.dayofyear

# ----------------------------------------------------------------------
# 2.3. İklimsel Trend Analizi
# Yıllık ve Aylık Ortalamalar
# ----------------------------------------------------------------------

# Yıllık Ortalama Sıcaklık Trendi
annual_avg_temp = df.groupby('Year')['TAVG'].mean()
print("\n🔥 Yıllık Ortalama Sıcaklıklar (İklimsel Trend):\n", annual_avg_temp.map('{:.2f}'.format))

# Aylık Ortalama Sıcaklıklar (Mevsimsel Kalıp)
monthly_avg_temp = df.groupby('Month')['TAVG'].mean()
print("\n❄️ Aylık Ortalama Sıcaklıklar (Mevsimsel Kalıp):\n", monthly_avg_temp.map('{:.2f}'.format))

# ----------------------------------------------------------------------
# 2.4. Aykırı Olay Analizi
# En Sıcak ve En Soğuk Günler
# ----------------------------------------------------------------------

# En sıcak 5 gün
hottest_days = df.nlargest(5, TMAX_COLUMN)[[TMAX_COLUMN, 'TMIN']]
print("\n🌡️ En Sıcak 5 Gün (TMAX):\n", hottest_days)

# En soğuk 5 gün
coldest_days = df.nsmallest(5, TMIN_COLUMN)[[TMAX_COLUMN, 'TMIN']]
print("\n🥶 En Soğuk 5 Gün (TMIN):\n", coldest_days)

print("-" * 50)
<hr>

Aşama 3: Veri Görselleştirme (Matplotlib)
Bu aşamada hesaplanan trendler ve kalıplar görselleştirilir.

Python

print("✅ Aşama 3 Başladı: Veri Görselleştirme")
print("-" * 50)

# ----------------------------------------------------------------------
# 3.1. Günlük Sıcaklık Trendi ve Hareketli Ortalama
# ----------------------------------------------------------------------

plt.figure(figsize=(14, 6))
plt.plot(df.index, df[TMAX_COLUMN], label='Günlük Maks. Sıcaklık', alpha=0.6, color='orangered')
plt.plot(df.index, df[TMIN_COLUMN], label='Günlük Min. Sıcaklık', alpha=0.6, color='dodgerblue')

# Yıllık iklim trendini görmek için 365 günlük Hareketli Ortalama (Moving Average)
df['TAVG_MA_365'] = df['TAVG'].rolling(window=365).mean()
plt.plot(df.index, df['TAVG_MA_365'], label='365 Günlük Hareketli Ortalama', color='black', linewidth=2)

plt.title('İstanbul Günlük Sıcaklık Trendi (Son 10 Yıl)')
plt.xlabel('Tarih')
plt.ylabel('Sıcaklık (°C)')
plt.legend()
plt.tight_layout()
plt.show()


# ----------------------------------------------------------------------
# 3.2. Yıllık Ortalama Sıcaklık Trendi (Trend Analizi)
# ----------------------------------------------------------------------

plt.figure(figsize=(10, 5))
annual_avg_temp.plot(kind='line', marker='o', color='purple')
plt.title('Yıllık Ortalama Sıcaklık Değişimi (İklimsel Trend)')
plt.xlabel('Yıl')
plt.ylabel('Ortalama Sıcaklık (°C)')
plt.grid(True)
plt.tight_layout()
plt.show()


# ----------------------------------------------------------------------
# 3.3. Mevsimsel Kalıp (Aylık Ortalamalar)
# ----------------------------------------------------------------------

plt.figure(figsize=(8, 6))
monthly_avg_temp.plot(kind='bar', color='teal')
plt.title('Aylık Ortalama Sıcaklık Kalıbı (Mevsimsellik)')
plt.xlabel('Ay')
plt.ylabel('Ortalama Sıcaklık (°C)')
plt.xticks(ticks=np.arange(12), labels=['Ocak', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'], rotation=45)
plt.tight_layout()
plt.show()


# ----------------------------------------------------------------------
# 3.4. Yağış (PRCP) Analizi
# PRCP sütunu milimetre (mm) veya inç (in) cinsinden günlük yağışı ifade eder
# PRCP sütunu varsayılmıştır.
# ----------------------------------------------------------------------
PRCP_COLUMN = 'PRCP'

# Yıllık Toplam Yağış
annual_prcp = df.groupby('Year')[PRCP_COLUMN].sum()

plt.figure(figsize=(10, 5))
annual_prcp.plot(kind='bar', color='skyblue')
plt.title('Yıllık Toplam Yağış Miktarı')
plt.xlabel('Yıl')
plt.ylabel('Toplam Yağış (mm/inç)')
plt.grid(axis='y')
plt.tight_layout()
plt.show()

print("-" * 50)