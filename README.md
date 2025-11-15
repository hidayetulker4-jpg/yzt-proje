# 🌧️ Hava Durumu Veri Analizi ve Görselleştirme

Bu depo, sağlanan `weather.csv` dosyasındaki günlük yağış ve kar yağışı verilerini analiz etmek ve görselleştirmek için oluşturulmuştur. Çalışma, veri temizleme, mevsimsel eğilim analizi ve sonuçların **Pandas**, **NumPy** ve **Matplotlib** kütüphaneleri kullanılarak görsel sunumunu içerir.

---

## 🚀 Proje Amacı

Projenin temel amacı, belirli bir zaman dilimi içerisindeki günlük ve aylık hava durumu olaylarını (yağış ve kar yağışı) inceleyerek aşağıdaki bilgileri ortaya çıkarmaktır:

1.  **Günlük Trendler:** Aykırı ve şiddetli hava olaylarının (şiddetli yağış/kar) zaman çizelgesindeki yerini belirlemek.
2.  **Mevsimsel Kalıplar:** Aylık toplamlar üzerinden yağış ve kar yağışının yıl içindeki dağılımını ve yoğunlaştığı ayları tespit etmek.

---

## 📊 Veri Seti

* **Dosya Adı:** `weather.csv`
* **İçerik:** Belirli bir bölgeye ait zaman serisi formatında günlük hava durumu verileri.
* **Temel Sütunlar:**
    * `time`: Tarih ve zaman bilgisi.
    * `precipitation_mm`: Günlük yağış miktarı (milimetre).
    * `snowfall_cm`: Günlük kar yağışı miktarı (santimetre).

---

## 🛠️ Analiz Yöntemleri

### 1. Veri Hazırlığı ve Temizleme
* Veri seti **Pandas** kullanılarak yüklenmiş ve noktalı virgül (`;`) ayırıcı ile okunmuştur.
* `time` sütunu **`datetime`** formatına dönüştürülmüş ve DataFrame'in indeksi olarak atanmıştır.
* Eksik değerler (NaN), hava durumu verilerinde sıklıkla olduğu gibi **0 (sıfır)** ile doldurulmuştur.

### 2. Keşifsel Veri Analizi (EDA)
* **`resample('M')`** metodu kullanılarak günlük veriler aylık bazda toplanmış ve **aylık toplam yağış/kar** miktarları hesaplanmıştır.

---

## 📈 Görselleştirme Sonuçları

Analizler sonucunda iki ana görsel dosyası oluşturulmuştur.

### 1. `gunluk_hava_olaylari_trendi.png` (Günlük Trend)

Bu görsel, günlük bazda yağış ve kar yağışının zaman içindeki değişimini gösteren **çizgi grafiklerdir**.

![Günlük Hava Olayları Trendi](gunluk_hava_olaylari_trendi.png)

* **Günlük Yağış Miktarı (Üst Grafik):**
    * Genel olarak düşük yağış seviyelerinin olduğu görülmektedir.
    * Belirgin bir **aykırı değer** göze çarpmaktadır: Yaklaşık olarak **Haziran başlarında (2024-06)**, günlük yağış miktarının **80 mm'nin üzerine** çıktığı şiddetli bir yağış olayı yaşanmıştır.
* **Günlük Kar Yağışı Miktarı (Alt Grafik):**
    * Kar yağışının **Mart 2024 sonu** ve **Nisan 2024 ortası** gibi kısa, yoğun dönemlerde gerçekleştiği ve miktarının **1 cm'yi aşmadığı** görülmektedir.

### 2. `aylik_toplam_hava_olaylari.png` (Aylık Toplam ve Mevsimsel Kalıp)

Bu görsel, aylık toplam yağış ve kar yağışını gösteren **çubuk grafiklerdir**.

![Aylık Toplam Hava Olayları](aylik_toplam_hava_olaylari.png)

* **Aylık Toplam Yağış Miktarı (Üst Grafik):**
    * Yağışın **Nisan (2024-04)**, **Mayıs (2024-05)** ve **Haziran (2024-06)** aylarında zirve yaptığı görülmektedir.
    * **Mayıs 2024**, **175 mm'nin üzerindeki** toplam yağış miktarı ile en yağışlı aydır.
    * **Mart 2024**, yaklaşık **30 mm** ile en az yağış alan ay olarak görünmektedir.
* **Aylık Toplam Kar Yağışı Miktarı (Alt Grafik):**
    * Kar yağışının sadece **Mart 2024** (yaklaşık 1 cm) ve **Nisan 2024** (yaklaşık 1.4 cm) aylarında gerçekleştiği; Mayıs, Haziran ve Temmuz aylarında **sıfır** olduğu açıkça görülmektedir.
    * **Nisan 2024**, en fazla kar yağışının görüldüğü aydır.