# 📊 Smart Chart AI

> **Otomatik Analiz & Grafik Dedektifi Paneli**  
> Python (Streamlit), R (ggplot2) ve Google Gemini 1.5 Flash'ı birleştirerek veri görselleştirmeyi devrim niteliğinde değiştiriyor

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![R](https://img.shields.io/badge/R-4.0+-blue.svg)](https://www.r-project.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red.svg)](https://streamlit.io/)
[![Gemini](https://img.shields.io/badge/Gemini-1.5%20Flash-orange.svg)](https://ai.google.dev/)

---

## 🚀 Özellikler

### 🔍 Otomatik Analiz
- **CSV Yükleme**: Veri dosyanızı sürükle-bırak ile yükleyin
- **Otomatik Grafik Oluşturma**: R (ggplot2) kullanarak 10 farklı görselleştirme türü oluşturur
- **Kod Yazmaya Gerek Yok**: Tek satır kod yazmadan profesyonel grafikler elde edin
- **Oluşturulan Grafik Türleri**:
  1. 📊 Histogram
  2. 📈 Yoğunluk Grafiği
  3. 📦 Kutu Grafiği
  4. 🎻 Keman Grafiği
  5. 🔵 Dağılım Grafiği
  6. 🫧 Baloncuk Grafiği
  7. 🔥 Isı Haritası (Korelasyon Matrisi)
  8. 📉 Çizgi Grafiği
  9. 📊 Sütun Grafiği
  10. 🌳 Ağaç Haritası/Kutupsal Grafik

### 🕵️ Grafik Dedektifi
- **Görsel Yükleme**: Herhangi bir grafik görseli yükleyin (PNG/JPG)
- **AI Destekli Analiz**: Google Gemini 1.5 Flash grafik türünü belirler
- **Kod Üretimi**: Grafiği yeniden oluşturmak için otomatik olarak R (ggplot2) kodu üretir
- **Öğrenme Aracı**: Belirli görselleştirmelerin nasıl oluşturulacağını anlamak için mükemmel

---

## 🛠️ Kurulum

### Ön Gereksinimler

1. **Python 3.7+** yüklü olmalı
2. **R 4.0+** yüklü olmalı ve gerekli paketler kurulu olmalı
3. **Google Gemini API Anahtarı** ([Google AI Studio](https://makersuite.google.com/app/apikey)'dan alın)

### Adım 1: Python Bağımlılıklarını Yükleyin

```bash
pip install -r requirements.txt
```

Veya manuel olarak:
```bash
pip install streamlit pandas google-generativeai python-dotenv Pillow
```

### Adım 2: R Bağımlılıklarını Yükleyin

R veya RStudio'yu açın ve çalıştırın:

```r
install.packages(c("ggplot2", "dplyr", "tidyr", "viridis", "treemapify"))
```

Veya komut satırından:
```bash
Rscript -e "install.packages(c('ggplot2', 'dplyr', 'tidyr', 'viridis', 'treemapify'), repos='https://cran.rstudio.com/')"
```

### Adım 3: API Anahtarını Ayarlayın

Proje kök dizininde bir `.env` dosyası oluşturun:

```env
GOOGLE_API_KEY=api_anahtarınız_buraya
```

Alternatif olarak, API anahtarını doğrudan uygulamanın yan menüsüne girebilirsiniz.

### Adım 4: Kurulumu Doğrulayın

Her şeyin doğru kurulduğundan emin olmak için doğrulama scriptlerini çalıştırın:

**Python bağımlılıkları:**
```bash
python verify_setup.py
```

**R bağımlılıkları:**
```bash
Rscript verify_setup.R
```

`Rscript`'in sistem PATH'inizde olduğundan emin olun:
```bash
Rscript --version
```

---

## ▶️ Kullanım

### Uygulamayı Başlatma

```bash
streamlit run app.py
```

Uygulama varsayılan tarayıcınızda `http://localhost:8501` adresinde açılacaktır

### Otomatik Analiz Kullanımı

1. **Otomatik Analiz** sekmesine gidin
2. "Bir CSV dosyası seçin"e tıklayın ve veri dosyanızı seçin
3. **"R ile Analiz Et"** düğmesine tıklayın
4. Grafiklerin oluşturulmasını bekleyin (genellikle 10-30 saniye)
5. Oluşturulan görselleştirmeleri inceleyin

### Grafik Dedektifi Kullanımı

1. **Grafik Dedektifi** sekmesine gidin
2. Yan menüden Google Gemini API anahtarınızı girin (.env'de yoksa)
3. Bir grafik görseli yükleyin
4. **"Gemini ile Grafik Analiz Et"** düğmesine tıklayın
5. AI analizini ve oluşturulan R kodunu inceleyin

---

## 📁 Proje Yapısı

```
Smart-Chart-AI/
│
├── app.py                          # Ana Streamlit uygulaması
├── charts.R                        # Grafik oluşturma için R scripti
├── requirements.txt                # Python bağımlılıkları
├── README.md                       # Bu dosya
├── whitepaper_for_notebooklm.md    # NotebookLM için teknik dokümantasyon
├── .env                            # API anahtarları (bu dosyayı oluşturun)
└── plots/                          # Oluşturulan grafikler (otomatik oluşturulur)
```

---

## 🎨 Nasıl Çalışır

### Otomatik Analiz Akışı

```
CSV Yükleme → Python dosyayı kaydeder → Rscript charts.R → 
R 10 PNG oluşturur → Python grid'de gösterir
```

### Grafik Dedektifi Akışı

```
Görsel Yükleme → Gemini 1.5 Flash Vision API → 
Grafik Analizi → R Kodu Üretimi → Sonuçları Göster
```

---

## 🔧 Teknik Detaylar

### Python Bileşenleri
- **Streamlit**: Web arayüzü ve UI
- **Pandas**: Veri işleme
- **Subprocess**: R script çalıştırma
- **Google Generative AI**: Grafik analizi

### R Bileşenleri
- **ggplot2**: Görselleştirme motoru
- **dplyr/tidyr**: Veri manipülasyonu
- **viridis**: Renk ölçekleri
- **treemapify**: Ağaç haritası oluşturma

### AI Modeli
- **Gemini 1.5 Flash**: Grafik tanıma ve kod üretimi için çok modlu AI

---

## 📝 Örnek Veri

Proje test için örnek CSV dosyaları içerir:
- `Iris.csv` - Klasik iris veri seti
- `penguins_lter.csv` - Penguen ölçümleri
- `gender_submission.csv` - Örnek gönderim verisi

---

## 🐛 Sorun Giderme

### R Script Bulunamadı
- **Windows**: R'yi PATH'e ekleyin veya tam yolu kullanın: `C:\Program Files\R\R-4.x.x\bin\Rscript.exe`
- **Mac/Linux**: R'nin yüklü olduğundan emin olun: `which Rscript`

### Grafikler Oluşturulmuyor
- Uygulamadaki R script çıktısını hata mesajları için kontrol edin
- Tüm R paketlerinin yüklü olduğundan emin olun
- CSV dosyasının sayısal sütunları olduğunu doğrulayın

### Gemini API Hataları
- API anahtarının doğru olduğunu doğrulayın
- API kotası/sınırlarını kontrol edin
- İnternet bağlantısı olduğundan emin olun

### İzin Hataları
- `plots/` dizini için yazma izinlerinin olduğundan emin olun
- Yüklenen CSV dosyasındaki dosya izinlerini kontrol edin

---

## 🎓 Öğrenme Kaynakları

- [Streamlit Dokümantasyonu](https://docs.streamlit.io/)
- [ggplot2 Dokümantasyonu](https://ggplot2.tidyverse.org/)
- [Google Gemini API](https://ai.google.dev/docs)
- [R for Data Science](https://r4ds.had.co.nz/)

---

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen bir Pull Request göndermekten çekinmeyin.

---

## 📄 Lisans

Bu proje açık kaynaklıdır ve MIT Lisansı altında mevcuttur.

---

## 🙏 Teşekkürler

- Harika framework için **Streamlit** ekibine
- Grafik dilbilgisi için **ggplot2** yaratıcılarına
- Gemini 1.5 Flash API için **Google**'a
- Mükemmel istatistiksel araçlar için **R Topluluğu**'na

---

## 📧 Destek

Sorunlar, sorular veya öneriler için lütfen GitHub'da bir issue açın.

---

**Python, R ve AI ile ❤️ ile yapıldı**

*"Veri görselleştirmede yerçekimini yenmek, bir grafikten bir grafiğe."*
