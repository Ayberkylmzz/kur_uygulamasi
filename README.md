# 🚀 TCMB Döviz Kuru ve Analiz Sistemi

Bu proje, Türkiye Cumhuriyet Merkez Bankası (TCMB) veri servislerini kullanarak döviz kurlarını çeken, veritabanı önbellekleme (caching) mekanizması ile performans sağlayan ve verileri Excel formatında dışa aktarabilen modern bir Backend uygulamasıdır.

---

## 🛠 Kullanılan Teknolojiler

- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Veritabanı:** PostgreSQL
- **Konteynerleştirme:** Docker, Docker Compose
- **Veri İşleme:** Pandas, Requests, XML Parsing
- **Ön Yüz:** HTML5, CSS3 (Dark Glassmorphism Tasarım), JavaScript (Chart.js)

---

## 📋 Özellikler

- [✓] **Tarih Bazlı Kur Sorgulama:** TCMB XML verilerini güncel olarak çeker.
- [✓] **Veritabanı Cache:** İlk sorgudan sonra veriler PostgreSQL'de saklanır, ikinci kez aynı tarih sorgulandığında veritabanı üzerinden yanıt döner.
- [✓] **Excel Export:** Sorgulanan verileri anlık olarak Excel dosyasına dönüştürüp indirme imkanı.
- [✓] **Hata Yönetimi:** Hafta sonu ve resmi tatil gibi veri bulunmayan günler için güvenli hata yönetimi.
- [✓] **Görselleştirme:** Seçilen iki tarih arasındaki kur değişimini grafiksel olarak analiz etme.

---

## ⚙️ Kurulum ve Çalıştırma

Projeyi yerel bilgisayarınızda ayağa kaldırmak için aşağıdaki adımları takip edin.

### Gereksinimler

- Docker ve Docker Compose kurulu olmalıdır.

### Adımlar

**1. Depoyu klonlayın:**

```bash
git clone <github-repo-linkiniz>
cd kur_uygulamasi
```

**2. Çevresel Değişkenleri Ayarlayın:**

`.env.example` dosyasını kopyalayın ve `.env` adıyla kaydedip gerekli bilgileri girin:

```bash
cp .env.example .env
```

**3. Projeyi Docker ile başlatın:**

```bash
docker compose up --build
```

**4. Uygulamaya erişin:**

Tarayıcınızda [http://localhost:5001](http://localhost:5001) adresine gidin.

---

## 🧪 Testler

Projenin temel işlevselliğini doğrulamak için birim testlerini şu komutla çalıştırabilirsiniz:

```bash
docker compose exec web python -m unittest discover -s tests
```

---

## 🏗 Mimari Yapı

Proje, katmanlı mimari prensibine göre tasarlanmıştır:

| Dosya / Klasör | Açıklama |
|---|---|
| `app/services.py` | TCMB API servisleri ve XML işleme mantığı |
| `app/routes.py` | HTTP istek yönetimi ve Excel çıktı üretimi |
| `app/models.py` | PostgreSQL veritabanı şeması ve SQLAlchemy modelleri |
| `app/static/` | CSS ve JS dosyaları |
| `app/templates/` | HTML arayüzleri |
| `tests/` | Uygulama servislerini doğrulayan birim testleri |

---

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.