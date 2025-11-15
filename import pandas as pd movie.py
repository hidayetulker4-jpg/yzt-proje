import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# FONKSİYON TANIMI: SÜRE TEMİZLEME

def runtime_to_minutes(runtime_str):
    """
    Film süresi dizesini (örn: '2 h 29 min' veya '97 min') toplam dakikaya çevirir.
    Hata durumunda veya eksik veride NaN döndürür.
    """
    if pd.isna(runtime_str):
        return np.nan
    
    runtime_str = str(runtime_str).strip()
    
    # Sadece dakika formatı (örn: '97 min')
    if 'min' in runtime_str and 'h' not in runtime_str:
        try:
            return float(runtime_str.replace('min', '').strip())
        except ValueError:
            return np.nan
            
    # Saat ve dakika formatı (örn: '2 h 29 min' veya '1 h 8')
    elif 'h' in runtime_str:
        total_minutes = 0
        
        # Saati al ve dakikaya çevir
        h_parts = runtime_str.split('h')
        try:
            hours = int(h_parts[0].strip())
            total_minutes += hours * 60
        except ValueError:
            pass
        
        # Dakikayı al
        if len(h_parts) > 1 and 'min' in h_parts[1]:
             try:
                 minutes = int(h_parts[1].replace('min', '').strip())
                 total_minutes += minutes
             except ValueError:
                 pass
        
        return total_minutes
    
    # Ne 'h' ne de 'min' varsa (Zaten sayısal olabilir)
    try:
        return float(runtime_str)
    except ValueError:
        return np.nan

# Matplotlib stilini ayarlama
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("viridis")

# Aşama 1: Veri Yükleme ve Hazırlık (Pandas)

FILE_PATH = 'imdb_movies.csv' 
df = pd.read_csv(FILE_PATH)

df.columns = df.columns.str.strip().str.lower() 
print("✅ Sütun adları temizlendi ve küçük harfe dönüştürüldü.")

# KRİTİK KONTROL VE DÜZELTME

# 1. 'Runtime' Sütununu Temizleme ve Sayıya Dönüştürme
df['runtime'] = df['runtime'].apply(runtime_to_minutes) 
df['runtime'] = df['runtime'].fillna(df['runtime'].mean())


# Aşama 2: Keşifsel Veri Analizi (EDA) (Pandas & Numpy)

print("\n✅ Aşama 2 Başladı: Keşifsel Veri Analizi (EDA)")
print("-" * 60)

# 1. Temel İstatistikler
print("\n--- Temel İstatistikler ---")
print(df[['imdbrating', 'runtime', 'imdbvotes']].describe())

# 2. En Popüler Türler (Genre)
genre_counts = df['genre'].str.split(', ').explode().value_counts()
top_10_genres = genre_counts.nlargest(10)
print("\n--- En Popüler 10 Film Türü ---")
print(top_10_genres)

# 3. IMDb Puanına Göre En İyi Yönetmenler
director_stats = df.groupby('director').agg(
    Avg_Rating=('imdbrating', 'mean'), 
    Film_Count=('title', 'count')      
).reset_index()

successful_directors = director_stats[director_stats['Film_Count'] >= 5]
top_10_directors = successful_directors.nlargest(10, 'Avg_Rating')
print("\n--- En Az 5 Film Çekmiş En İyi 10 Yönetmen (Ortalama Puana Göre) ---")
print(top_10_directors)

# Aşama 3: Veri Görselleştirme (Matplotlib & Seaborn)

print("\n✅ Aşama 3 Başladı: Veri Görselleştirme")
print("-" * 60)

# 3.1. IMDb Puanı Dağılımı (Histogram)
plt.figure(figsize=(10, 6))
sns.histplot(df['imdbrating'], bins=15, kde=True, color='purple') 
plt.title('IMDb Puanı Dağılımı')
plt.xlabel('IMDb Puanı')
plt.ylabel('Film Sayısı')
plt.savefig('imdb_puan_dagilimi.png')
plt.close()

# 3.2. En Popüler 10 Türün Frekansı (Çubuk Grafik)
plt.figure(figsize=(12, 6))
sns.barplot(x=top_10_genres.index, y=top_10_genres.values, palette='plasma')
plt.title('En Popüler 10 Film Türü')
plt.xlabel('Tür')
plt.ylabel('Film Sayısı')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('top_10_tur_frekansi.png')
plt.close()

# 3.3. Film Süresi (Runtime) ve Puan İlişkisi (Scatter Plot)
plt.figure(figsize=(10, 6))
sns.scatterplot(x='runtime', y='imdbrating', data=df, alpha=0.6, hue='imdbrating', palette='coolwarm') 
plt.title('Film Süresi vs. IMDb Puanı İlişkisi')
plt.xlabel('Film Süresi (Dakika)')
plt.ylabel('IMDb Puanı')
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig('süre_puan_iliskisi.png')
plt.close()

# Aşama 4: Raporlama

print("\n✅ Aşama 4 Başladı: Raporlama ve Değerlendirme")
print("-" * 60)

# 4.1. Başarıyı Etkileyen Faktörlerin Korelasyonu
rating_runtime_corr = df['imdbrating'].corr(df['runtime']) 

print(f"\n--- Başarıyı Etkileyen Faktörler ---")
print(f"IMDb Puanı ve Süre (Runtime) Arasındaki Korelasyon: {rating_runtime_corr:.2f}")

if rating_runtime_corr > 0.3:
    print("Yorum: Pozitif korelasyon vardır. Genellikle uzun filmlerin puanı biraz daha yüksek olma eğilimindedir.")
elif rating_runtime_corr < -0.3:
    print("Yorum: Negatif korelasyon vardır. Genellikle kısa filmlerin puanı daha yüksek olma eğilimindedir.")
else:
    print("Yorum: Korelasyon zayıftır. Film süresinin IMDb puanı üzerinde güçlü ve doğrudan bir etkisi yoktur.")

# 4.2. En Yüksek Puanlı Filmler
top_5_rated = df[['title', 'imdbrating', 'director']].nlargest(5, 'imdbrating')
print("\n--- En Yüksek Puanlı 5 Film ---")
print(top_5_rated)

print("-" * 60)
print("ANALİZ TAMAMLANDI. Lütfen bu güncel kodu kullanarak tekrar deneyin.")