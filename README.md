# YMH219-ImageClassifier

ML.NET ile bir görüntünün **daire**, **kare** veya **üçgen** olduğunu tahmin eden Windows Forms uygulaması.

**Öğrenci:** [Ad Soyad] — [Öğrenci No]

## Kullanılan teknolojiler
- C#, .NET 8, Windows Forms
- Microsoft.ML 4.0.0
- Microsoft.ML.ImageAnalytics 4.0.0 (görüntü dosyalarını okuma)
- Microsoft.ML.Vision 4.0.0 (görüntü sınıflandırma, MobileNetV2 transfer öğrenme)
- SciSharp.TensorFlow.Redist 2.3.1 (CPU)

## Kurulum ve çalıştırma
1. Visual Studio'da ".NET masaüstü geliştirme" iş yükü ve .NET 8 SDK kurulu olmalı.
2. `ImageClassifier/ImageClassifier.csproj` dosyasını açın; NuGet paketleri geri yüklenir.
3. F5 ile çalıştırın.
4. **Modeli Eğit** ile `dataset/train` klasörünü seçin (ilk eğitimde internet gerekir).
5. **Görüntü Seç** ile `dataset/test` içinden bir dosya seçin.

## Özellikler
- Seçilen görüntüyü PictureBox'ta gösterme, etiket ve güven skoru
- Tüm sınıfların skorlarını listeleme
- Klasördeki görüntüleri toplu tahmin etme
- Sonuçları CSV dosyasına kaydetme
- Eksik model ve geçersiz dosya için hata mesajları

## Veri seti ve eğitim ortamı
- 3 kategori, kategori başına 80 sentetik görüntü (224x224), `make_dataset.py` ile üretildi.
- Ayrı deneme için 12 görüntü: `dataset/test`
- Eğitim ortamı: CPU

## Ekran görüntüleri
![Tekli tahmin]c:\Users\Selim\Desktop\YMH219-ImageClassifier\screenshots\Ekran görüntüsü 2026-12-07 221833.png
![Toplu tahmin]c:\Users\Selim\Desktop\YMH219-ImageClassifier\screenshots\Ekran görüntüsü 2026-12-07 222047.png

## Bilinen sınırlamalar
- Model yalnızca sade zeminli sentetik şekillerle eğitildi; gerçek fotoğraflarda başarısı düşük olur.
- Üç sınıftan biri olmayan görüntüler de bu sınıflardan birine atanır.
- Yalnızca 64 bit Windows hedeflenir.
- Proje yolunda Türkçe karakter olması TensorFlow'da sorun çıkarabilir.
