\# 📺 YouTube Comment Scraper (Excel Exporter)



Bu araç, \*\*YouTube Data API v3\*\* kullanarak herhangi bir YouTube videosundaki yorumları belirlediğiniz limitler dahilinde çeker ve analiz edilebilir bir \*\*Excel (`.xlsx`)\*\* dosyasına dönüştürür.



\---



\## ✨ Öne Çıkan Özellikler



\- \*\*Otomatik URL Analizi:\*\* Video ID'sini standart veya kısaltılmış YouTube linklerinden otomatik olarak ayıklar.

\- \*\*Esnek Limitler:\*\* Kaç yorum çekmek istediğinizi siz belirlersiniz.  

&#x20; Örnek: `100`, `1000`, `10000+`

\- \*\*Zengin Veri Seti:\*\*  

&#x20; Aşağıdaki bilgileri dışa aktarır:

&#x20; - Yazar adı

&#x20; - Yorum metni

&#x20; - Beğeni sayısı

&#x20; - Yayınlanma tarihi

\- \*\*İlerleme Takibi:\*\* `tqdm` kütüphanesi ile terminal üzerinden işlemin ne kadarının tamamlandığını anlık görebilirsiniz.



\---



\## 🛠️ Kurulum ve Hazırlık



\### 1) Depoyu klonlayın



```bash

git clone https://github.com/mertyigitdagli/youtube-comment-scraper.git

cd youtube-comment-scraper



\### 2) Gerekli kütüphaneleri yükleyin



```bash
pip install -r requirements.txt





\### 3) YouTube API anahtarı alın

&#x09;Google Cloud Console adresine gidin.

&#x09;Yeni bir proje oluşturun.

&#x09;YouTube Data API v3 servisini etkinleştirin.

&#x09;Credentials (Kimlik Bilgileri) sekmesinden yeni bir API Key oluşturun.





\### 🚀 Kullanım



Scripti çalıştırdığınızda sizden sırasıyla şu bilgiler istenir:



Video URL’si

API anahtarınız

Çekilecek yorum miktarı



Çalıştırmak için: 

python main.py





\### 📦 Bağımlılıklar

Bu proje aşağıdaki Python kütüphanelerini kullanır:

google-api-python-client

pandas

tqdm

openpyxl



\### 📌 Gereksinimler

Python 3.8+

İnternet bağlantısı

Geçerli bir YouTube Data API v3 anahtarı





