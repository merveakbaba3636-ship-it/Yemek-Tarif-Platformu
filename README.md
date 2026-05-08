## 📖 Kullanım Kılavuzu

### 🔑 Giriş ve Kayıt

#### Varsayılan Hesaplar

| Kullanıcı Adı | Şifre | Rol | Açıklama |
|--------------|-------|-----|----------|
| `admin` | `admin123` | Admin | Tüm yetkilere sahip yönetici |
| `Şef Ahmet` | `user123` | Kullanıcı | Demo kullanıcı hesabı |

#### Yeni Kayıt
1. Giriş ekranında "Yeni Hesap Oluştur" butonuna tıklayın
2. Ad Soyad, E-Mail ve Şifre bilgilerini girin
3. "Kayıt Ol" butonuna tıklayın
4. Başarılı kayıt sonrası giriş sayfasına yönlendirilirsiniz

> ⚠️ **Güvenlik Uyarısı:** İlk girişten sonra varsayılan şifreleri değiştirmeniz önerilir!

### 📊 Dashboard Kullanımı

Dashboard, sistemin ana sayfasıdır ve şu bilgileri gösterir:

1. **KPI Kartları:**
   - 📖 Toplam Tarif: Sistemdeki toplam tarif sayısı
   - 👥 Kullanıcı: Aktif kullanıcı sayısı
   - 💬 Yorumlar: Toplam yorum sayısı
   - 💝 Favori: Toplam favori sayısı
   - ⭐ Ort. Puan: Tüm tariflerin ortalama puanı

2. **Tarif Tablosu:**
   - ID, Tarif Adı, Kategori, Zorluk, Süre, Puan, Malzemeler
   - Arama çubuğu ile anlık filtreleme
   - Sütun başlıklarına tıklayarak sıralama

### ➕ Tarif Ekleme

1. **Temel Bilgiler:**
   - 📛 Ad: Tarifin adı (zorunlu)
   - 📂 Kategori: Ana Yemek, Çorba, Tatlı, Salata, İçecek, Atıştırmalık, Kahvaltı, Diğer
   - ⏱️ Hazırlama Süresi: Dakika cinsinden
   - 🔥 Pişirme Süresi: Dakika cinsinden
   - 🍽️ Porsiyon: Kişi sayısı
   - 📊 Zorluk: Kolay, Orta, Zor

2. **Detay Bilgiler:**
   - 🔥 Kalori: kcal cinsinden
   - 📝 Açıklama: Tarifin kısa tanımı
   - 📋 Yapılış: Adım adım hazırlama talimatları

3. **Malzeme Ekleme:**
   - Malzeme adı (zorunlu)
   - Miktar (örn: 2)
   - Birim (örn: su bardağı, gram, adet)

4. "✅ Tarifi Kaydet" butonuna tıklayın

### 📖 Tarif Detay

Sol taraftaki listeden bir tarif seçin:

1. **Tarif Bilgileri:**
   - Zorluk seviyesi, toplam süre, porsiyon, kalori
   - Açıklama metni

2. **🥘 Malzemeler:**
   - Tüm malzemeler listelenir

3. **📋 Yapılış:**
   - Adım adım tarif talimatları

4. **⭐ Puanlama:**
   - 1-5 arası puan verebilirsiniz
   - Her kullanıcı bir tarife bir kez puan verebilir
   - Puanınızı istediğiniz zaman güncelleyebilirsiniz

5. **💬 Yorum:**
   - Tarife yorum ekleyebilirsiniz
   - Yorumlar en son eklenen en üstte olacak şekilde sıralanır

6. **❤️ Favori:**
   - Tarifi favorilere ekleyebilir/çıkarabilirsiniz

### 👥 Kullanıcı Yönetimi (Sadece Admin)

Admin kullanıcıları için özel yönetim paneli:

1. **Kullanıcı Listesi:**
   - Tüm kayıtlı kullanıcılar
   - ID, Ad, Email, Rol, Kayıt Tarihi, Son Giriş
   - Aktif/Pasif durumu

2. **Kullanıcı Ekleme:**
   - Ad Soyad (zorunlu)
   - Email (opsiyonel)
   - Şifre (en az 4 karakter)
   - Rol seçimi (kullanici/admin)
   - Biyografi (opsiyonel)
   - Aktif/Pasif durumu

3. **Kullanıcı Güncelleme:**
   - Listeden kullanıcı seçin
   - Bilgileri güncelleyin
   - Şifre alanını boş bırakırsanız şifre değişmez

### ❤️ Favorilerim

1. **Favori Listesi:**
   - Favorilere eklenen tüm tarifler
   - ID, Tarif Adı, Kategori, Zorluk, Puan

2. **Özellikler:**
   - 📊 Toplam favori sayısı ve kalori takibi
   - 📂 Kategori bazlı istatistikler
   - 🔍 Tarif detayına hızlı erişim (tarif adına tıklayın)
   - ❌ Tek tek veya toplu favori kaldırma

3. **İşlemler:**
   - "❌ Çıkar" sütununa tıklayarak tek tek kaldırma
   - "🗑️ Tüm Favorileri Kaldır" ile toplu temizleme

### 👤 Profilim

1. **Bilgiler:**
   - Ad Soyad
   - E-Mail
   - Biyografi

2. **Şifre Değiştirme:**
   - Yeni şifre girin (boş bırakılırsa değişmez)
   - "💾 Kaydet" ile güncelleyin

---

## 📁 Proje Yapısı

```
gourmetos/
│
├── main.py                    # Ana çalıştırıcı
├── requirements.txt           # Python bağımlılıkları
├── README.md                  # Proje dokümantasyonu
├── gourmetos.log              # Sistem log dosyası
│
├── backend/
│   ├── database.py            # SQLite veritabanı yöneticisi
│   └── models.py              # Veri modelleri (Kullanici, Tarif, Yorum, Malzeme)
│
├── gui/
│   ├── styles.py              # UI tema ve stil tanımlamaları (Koyu Pembe)
│   ├── login.py               # Giriş ve kayıt ekranı
│   ├── main_window.py         # Ana pencere ve sidebar navigasyon
│   ├── dashboard.py           # Dashboard ve KPI kartları
│   ├── tarif_ekle.py          # Tarif ekleme sayfası
│   ├── tarif_detay.py         # Tarif detay, puan ve yorum
│   ├── kullanici_yonetim.py   # Admin kullanıcı yönetimi
│   ├── favorilerim.py         # Favori tarifler sayfası
│   └── profil.py              # Kullanıcı profili
│
├── data/
│   └── gourmetos.db           # SQLite veritabanı dosyası
│
├── logs/
│   └── gourmetos.log          # Uygulama logları
│
├── exports/                   # Dışa aktarma dosyaları (ileride)
│   ├── csv/
│   ├── pdf/
│   └── excel/
│
└── backups/                   # Veritabanı yedekleri (ileride)
```

---

## 🗄️ Veritabanı Şeması

### Tablolar

```sql
-- Kullanıcılar
CREATE TABLE kullanicilar (
    id INTEGER PRIMARY KEY,
    ad TEXT NOT NULL,
    email TEXT DEFAULT '',
    sifre_hash TEXT DEFAULT '',
    rol TEXT DEFAULT 'kullanici',
    profil_resmi TEXT DEFAULT '',
    biyografi TEXT DEFAULT '',
    kayit_tarihi TEXT NOT NULL,
    son_giris TEXT DEFAULT '',
    aktif INTEGER DEFAULT 1
);

-- Tarifler
CREATE TABLE tarifler (
    id INTEGER PRIMARY KEY,
    ad TEXT NOT NULL,
    kategori TEXT DEFAULT 'Genel',
    hazirlama_suresi INTEGER DEFAULT 30,
    pisirme_suresi INTEGER DEFAULT 0,
    porsiyon INTEGER DEFAULT 4,
    zorluk TEXT DEFAULT 'Orta',
    aciklama TEXT DEFAULT '',
    yapilis TEXT DEFAULT '',
    resim_url TEXT DEFAULT '',
    kalori INTEGER DEFAULT 0,
    ekleyen_id INTEGER DEFAULT 1,
    ekleyen_ad TEXT DEFAULT 'Admin',
    goruntulenme INTEGER DEFAULT 0,
    favori_sayisi INTEGER DEFAULT 0,
    eklenme_tarihi TEXT NOT NULL
);

-- Malzemeler
CREATE TABLE malzemeler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarif_id INTEGER NOT NULL,
    ad TEXT NOT NULL,
    miktar TEXT NOT NULL,
    birim TEXT DEFAULT 'adet',
    FOREIGN KEY (tarif_id) REFERENCES tarifler(id) ON DELETE CASCADE
);

-- Puanlar
CREATE TABLE puanlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarif_id INTEGER NOT NULL,
    kullanici_id INTEGER NOT NULL,
    puan INTEGER CHECK(puan BETWEEN 1 AND 5),
    tarih TEXT NOT NULL,
    UNIQUE(tarif_id, kullanici_id)
);

-- Yorumlar
CREATE TABLE yorumlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarif_id INTEGER NOT NULL,
    kullanici_id INTEGER NOT NULL,
    kullanici_ad TEXT NOT NULL,
    metin TEXT NOT NULL,
    puan INTEGER DEFAULT 5,
    tarih TEXT NOT NULL,
    FOREIGN KEY (tarif_id) REFERENCES tarifler(id) ON DELETE CASCADE
);

-- Favoriler
CREATE TABLE favoriler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_id INTEGER NOT NULL,
    tarif_id INTEGER NOT NULL,
    eklenme_tarihi TEXT DEFAULT CURRENT_DATE,
    UNIQUE(kullanici_id, tarif_id),
    FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id) ON DELETE CASCADE,
    FOREIGN KEY (tarif_id) REFERENCES tarifler(id) ON DELETE CASCADE
);
```

### İndeksler

```sql
-- Kullanıcı indeksleri
CREATE UNIQUE INDEX idx_kullanici_ad ON kullanicilar(ad);
CREATE UNIQUE INDEX idx_kullanici_email ON kullanicilar(email);

-- Tarif indeksleri
CREATE INDEX idx_tarif_kategori ON tarifler(kategori);
CREATE INDEX idx_tarif_zorluk ON tarifler(zorluk);
CREATE INDEX idx_tarif_ekleyen ON tarifler(ekleyen_id);

-- Puan indeksleri
CREATE UNIQUE INDEX idx_puan_unique ON puanlar(tarif_id, kullanici_id);
CREATE INDEX idx_puan_tarif ON puanlar(tarif_id);

-- Favori indeksleri
CREATE UNIQUE INDEX idx_favori_unique ON favoriler(kullanici_id, tarif_id);
CREATE INDEX idx_favori_kullanici ON favoriler(kullanici_id);

-- Yorum indeksleri
CREATE INDEX idx_yorum_tarif ON yorumlar(tarif_id);
```

---

## 🍽️ Demo Veriler

Sistem ilk çalıştırıldığında aşağıdaki demo veriler otomatik olarak yüklenir:

### Örnek Tarifler

| ID | Tarif | Kategori | Zorluk | Süre | Kalori |
|----|-------|----------|--------|------|--------|
| 1 | İtalyan Pizza | Ana Yemek | Kolay | 45 dk | 850 kcal |
| 2 | Çikolatalı Sufle | Tatlı | Orta | 32 dk | 450 kcal |
| 3 | Mercimek Çorbası | Çorba | Kolay | 40 dk | 320 kcal |
| 4 | Tiramisu | Tatlı | Zor | 40 dk | 520 kcal |
| 5 | Köri Soslu Tavuk | Ana Yemek | Orta | 45 dk | 480 kcal |
| 6 | Sebzeli Noodle | Ana Yemek | Kolay | 25 dk | 380 kcal |
| 7 | Cheesecake | Tatlı | Zor | 80 dk | 620 kcal |
| 8 | Mantı | Ana Yemek | Zor | 80 dk | 700 kcal |

### Demo Kullanıcılar

| Kullanıcı | Şifre | Rol |
|-----------|-------|-----|
| Admin | admin123 | Admin |
| Şef Ahmet | user123 | Kullanıcı |

### Diğer Demo Veriler

- **40+ malzeme** (her tarif için 3-7 malzeme)
- **8 puan** (Şef Ahmet tarafından verilmiş)
- **5 yorum** (örnek kullanıcı yorumları)
- **4 favori** (Şef Ahmet'in favori tarifleri)

---

## ❓ Sık Sorulan Sorular

<details>
<summary><b>Program açılmıyor, ne yapmalıyım?</b></summary>

```bash
# 1. Python sürümünü kontrol edin
python --version  # 3.8 veya üzeri olmalı

# 2. Bağımlılıkları kontrol edin
pip list | findstr PyQt5  # Windows
pip list | grep PyQt5      # Linux/macOS

# 3. Veritabanını sıfırlayın (demo veriler yeniden yüklenir)
# Windows
del data\gourmetos.db

# Linux/macOS
rm data/gourmetos.db

# 4. Tekrar başlatın
python main.py
```
</details>

<details>
<summary><b>Şifremi unuttum, nasıl sıfırlarım?</b></summary>

**Yöntem 1:** Veritabanını sıfırlama
```bash
rm data/gourmetos.db
python main.py
# Varsayılan hesaplar yeniden oluşturulur
```

**Yöntem 2:** Admin hesabıyla giriş yapıp kullanıcı şifresini değiştirme
- Admin ile giriş yapın → Kullanıcı Yönetimi → Kullanıcıyı seçin → Yeni şifre girin → Güncelle
</details>

<details>
<summary><b>Veritabanı nerede saklanıyor?</b></summary>

SQLite veritabanı `data/gourmetos.db` dosyasında bulunur.
- Yedeklemek için bu dosyayı kopyalayın
- Başka bilgisayara taşımak için bu dosyayı yeni kurulumun `data/` klasörüne kopyalayın
</details>

<details>
<summary><b>Kendi tariflerimi nasıl eklerim?</b></summary>

1. "Tarif Ekle" sayfasına gidin
2. Tarif bilgilerini doldurun
3. Malzeme ekleyin
4. "✅ Tarifi Kaydet" butonuna tıklayın

Her malzeme için "➕ Ekle" butonuna tıklayarak malzeme listesine ekleyebilirsiniz.
</details>

<details>
<summary><b>Puan sistemi nasıl çalışıyor?</b></summary>

- Her kullanıcı bir tarife sadece **1 kez** puan verebilir
- Puanlar 1-5 arasındadır
- Puanınızı istediğiniz zaman **güncelleyebilirsiniz**
- Ortalama puan tüm kullanıcıların puanlarından hesaplanır
</details>

<details>
<summary><b>Admin ile normal kullanıcı arasındaki fark nedir?</b></summary>

| Özellik | Admin | Kullanıcı |
|---------|-------|-----------|
| Tarif Ekleme | ✅ | ✅ |
| Puan Verme | ✅ | ✅ |
| Yorum Yapma | ✅ | ✅ |
| Favorilere Ekleme | ✅ | ✅ |
| Profil Düzenleme | ✅ | ✅ |
| Kullanıcı Yönetimi | ✅ | ❌ |
| Tüm Kullanıcıları Görme | ✅ | ❌ |
| Kullanıcı Ekleme/Silme | ✅ | ❌ |
| Rol Değiştirme | ✅ | ❌ |
</details>

<details>
<summary><b>Favori tarifleri toplu olarak kaldırabilir miyim?</b></summary>

Evet! Favorilerim sayfasında:
- "🗑️ Tüm Favorileri Kaldır" butonu ile toplu temizlik
- "❌ Çıkar" sütununa tıklayarak tek tek kaldırma
- İşlem öncesi onay mesajı gösterilir
</details>

<details>
<summary><b>Tema rengini değiştirebilir miyim?</b></summary>

Evet! `gui/styles.py` dosyasındaki `Theme.DARK` sözlüğünü düzenleyerek:

```python
DARK = {
    "bg": "#1A0F1E",           # Arka plan rengi
    "accent": "#FF6B9D",       # Vurgu rengi
    "success": "#7BDF8C",      # Başarı rengi
    "warning": "#FFB347",      # Uyarı rengi
    "danger": "#FF6B6B",       # Tehlike rengi
    # ... diğer renkler
}
```
</details>

---

## 🔧 Geliştirici Notları

### Mimari
- **Desen:** MVC (Model-View-Controller) benzeri yapı
- **GUI:** PyQt5 ile component-based yaklaşım
- **Veritabanı:** SQLite3, WAL modu, thread-safe bağlantı
- **Kimlik Doğrulama:** SHA-256 hash ile şifre güvenliği

### Kod Standartları

```python
# Veritabanı sorguları
self.db.execute_query("SELECT * FROM tarifler WHERE kategori=?", (kat,))
self.db.execute_update("INSERT INTO tarifler(...) VALUES(...)", params)

# Model kullanımı
kullanici = Kullanici(id=1, ad="Admin", rol="admin")
tarif = Tarif(id=1, ad="Pizza", kategori="Ana Yemek")

# GUI bileşenleri
self.st = Styles()  # Stil objesi
card.setStyleSheet(self.st.card)  # Kart stili
btn.setStyleSheet(self.st.btn_primary())  # Buton stili
```

### Önemli Dosyalar

| Dosya | Açıklama | Önem |
|-------|----------|------|
| `backend/database.py` | Veritabanı yöneticisi | ⭐⭐⭐⭐⭐ |
| `gui/styles.py` | Tema ve stil tanımları | ⭐⭐⭐⭐⭐ |
| `gui/main_window.py` | Ana pencere ve navigasyon | ⭐⭐⭐⭐ |
| `backend/models.py` | Veri modelleri | ⭐⭐⭐⭐ |
| `main.py` | Uygulama başlatıcı | ⭐⭐⭐⭐ |

### Özelleştirme İpuçları

1. **Yeni Kategori Ekleme:**
```python
# tarif_ekle.py dosyasında
self.t_kat.addItems(["Yeni Kategori 1", "Yeni Kategori 2"])
```

2. **Varsayılan Porsiyon Değiştirme:**
```python
# models.py Tarif sınıfında
def __init__(self, ..., porsiyon: int = 4):  # 4'ü değiştirin
```

3. **Şifre Minimum Uzunluğu:**
```python
# login.py ve kullanici_yonetim.py dosyalarında
if len(sifre) < 6:  # 4 yerine 6 yapın
```
