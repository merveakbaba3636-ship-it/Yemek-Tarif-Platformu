"""
GourmetOS Ultimate - Ana Çalıştırıcı
"""
import sys
import os
import hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt5.QtWidgets import QApplication, QMessageBox, QSplashScreen
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor
from datetime import date, datetime

from backend.database import DatabaseManager
from backend.models import Kullanici
from gui.main_window import MainWindow
from gui.login import LoginDialog
from gui.styles import Theme


class GourmetOSApp:
    def __init__(self):
        print("🍳 GourmetOS Ultimate başlatılıyor...")
        self.db = DatabaseManager()
        self._init_data()
        print("✅ Sistem hazır!")
    
    def _init_data(self):
        """İlk verileri yükle"""
        admin = self.db.execute_query(
            "SELECT COUNT(*) as c FROM kullanicilar WHERE rol='admin'"
        )
        
        if admin[0]['c'] == 0:
            print("📦 İlk veriler yükleniyor...")
            bugun = date.today().strftime('%Y-%m-%d')
            
            # Admin kullanıcısı
            admin_hash = hashlib.sha256("admin123".encode()).hexdigest()
            self.db.execute_update(
                "INSERT INTO kullanicilar(id, ad, email, sifre_hash, rol, kayit_tarihi) "
                "VALUES(1, 'Admin', 'admin@gourmetos.com', ?, 'admin', ?)",
                (admin_hash, bugun)
            )
            
            # Demo kullanıcı
            user_hash = hashlib.sha256("user123".encode()).hexdigest()
            self.db.execute_update(
                "INSERT INTO kullanicilar(id, ad, email, sifre_hash, rol, "
                "profil_resmi, biyografi, kayit_tarihi) "
                "VALUES(2, 'Şef Ahmet', 'ahmet@mail.com', ?, 'kullanici', "
                "'', 'Tutkulu bir şef 👨‍🍳', ?)",
                (user_hash, bugun)
            )
            
            # Örnek tarifler
            tarifler = [
                (1, "İtalyan Pizza", "Ana Yemek", 30, 15, 4, "Kolay",
                 "Klasik İtalyan pizza tarifi", 
                 "1. Hamuru açın\n2. Domates sosunu yayın\n3. Mozzarella ve malzemeleri ekleyin\n4. 220°C'de 15dk pişirin",
                 "", 850),
                (2, "Çikolatalı Sufle", "Tatlı", 20, 12, 2, "Orta",
                 "Akışkan çikolatalı sufle",
                 "1. Çikolatayı eritin\n2. Yumurta ve unu karıştırın\n3. Kalıplara dökün\n4. 180°C'de 12dk pişirin",
                 "", 450),
                (3, "Mercimek Çorbası", "Çorba", 15, 25, 6, "Kolay",
                 "Geleneksel Türk mutfağı klasiği",
                 "1. Mercimekleri yıkayın\n2. Soğan ve havucu kavurun\n3. Mercimek ve suyu ekleyin\n4. Blenderdan geçirin",
                 "", 320),
                (4, "Tiramisu", "Tatlı", 40, 0, 8, "Zor",
                 "İtalyan tatlısı",
                 "1. Kedidillerini kahvede ıslatın\n2. Mascarpone kremasını hazırlayın\n3. Kat kat dizin\n4. En az 4 saat buzdolabında bekletin",
                 "", 520),
                (5, "Köri Soslu Tavuk", "Ana Yemek", 20, 25, 4, "Orta",
                 "Baharatlı Asya mutfağı",
                 "1. Tavukları marine edin\n2. Soğan ve sarımsağı kavurun\n3. Köri sosunu ekleyin\n4. Hindistan cevizi sütü ile pişirin",
                 "", 480),
                (6, "Sebzeli Noodle", "Ana Yemek", 15, 10, 2, "Kolay",
                 "Asya usulü noodle",
                 "1. Noodle'ları haşlayın\n2. Sebzeleri wok'ta soteleyin\n3. Noodle ve sosu ekleyin\n4. Karıştırarak pişirin",
                 "", 380),
                (7, "Cheesecake", "Tatlı", 30, 50, 10, "Zor",
                 "New York usulü cheesecake",
                 "1. Bisküvi tabanını hazırlayın\n2. Krem peynir karışımını yapın\n3. Fırında düşük ısıda pişirin\n4. Soğuyunca buzdolabında bekletin",
                 "", 620),
                (8, "Mantı", "Ana Yemek", 60, 20, 4, "Zor",
                 "Geleneksel Türk mantısı",
                 "1. Hamuru açın ve kareler kesin\n2. Kıymalı harcı koyun\n3. Mantıları kapatın ve haşlayın\n4. Yoğurt ve sos ile servis edin",
                 "", 700),
            ]
            
            for t in tarifler:
                self.db.execute_update(
                    "INSERT INTO tarifler(id, ad, kategori, hazirlama_suresi, "
                    "pisirme_suresi, porsiyon, zorluk, aciklama, yapilis, "
                    "resim_url, kalori, eklenme_tarihi) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                    (t[0], t[1], t[2], t[3], t[4], t[5], t[6], t[7], 
                     t[8], t[9], t[10], bugun)
                )
            
            # Malzemeler
            malzemeler = [
                (1, "Pizza Hamuru", "1", "adet"),
                (1, "Mozzarella Peyniri", "200", "gram"),
                (1, "Domates Sosu", "3", "yemek kaşığı"),
                (1, "Mantar", "100", "gram"),
                (1, "Zeytinyağı", "2", "yemek kaşığı"),
                (2, "Bitter Çikolata", "150", "gram"),
                (2, "Yumurta", "3", "adet"),
                (2, "Un", "2", "yemek kaşığı"),
                (2, "Tereyağı", "100", "gram"),
                (2, "Toz Şeker", "1/2", "su bardağı"),
                (3, "Kırmızı Mercimek", "2", "su bardağı"),
                (3, "Soğan", "1", "adet"),
                (3, "Havuç", "1", "adet"),
                (3, "Zeytinyağı", "3", "yemek kaşığı"),
                (3, "Tuz", "1", "tatlı kaşığı"),
                (4, "Kedi Dili Bisküvi", "24", "adet"),
                (4, "Mascarpone Peyniri", "500", "gram"),
                (4, "Espresso", "2", "fincan"),
                (4, "Kakao", "2", "yemek kaşığı"),
                (5, "Tavuk Göğsü", "500", "gram"),
                (5, "Köri Tozu", "3", "yemek kaşığı"),
                (5, "Hindistan Cevizi Sütü", "400", "ml"),
                (5, "Soğan", "1", "adet"),
                (5, "Sarımsak", "3", "diş"),
                (6, "Noodle", "250", "gram"),
                (6, "Havuç", "2", "adet"),
                (6, "Kabak", "1", "adet"),
                (6, "Soya Sosu", "3", "yemek kaşığı"),
                (6, "Susam Yağı", "1", "yemek kaşığı"),
                (7, "Bisküvi", "300", "gram"),
                (7, "Krem Peynir", "600", "gram"),
                (7, "Toz Şeker", "1", "su bardağı"),
                (7, "Yumurta", "4", "adet"),
                (7, "Vanilya", "1", "paket"),
                (8, "Un", "3", "su bardağı"),
                (8, "Kıyma", "300", "gram"),
                (8, "Soğan", "1", "adet"),
                (8, "Yoğurt", "2", "su bardağı"),
                (8, "Sarımsak", "2", "diş"),
                (8, "Tereyağı", "50", "gram"),
                (8, "Salça", "1", "yemek kaşığı"),
            ]
            
            for m in malzemeler:
                self.db.execute_update(
                    "INSERT INTO malzemeler(tarif_id, ad, miktar, birim) "
                    "VALUES(?,?,?,?)", m
                )
            
            # Puanlar
            puan_verileri = [
                (1, 2, 5), (2, 2, 4), (3, 2, 5), (4, 2, 5),
                (5, 2, 4), (6, 2, 3), (7, 2, 5), (8, 2, 4),
            ]
            for tid, uid, puan in puan_verileri:
                self.db.execute_update(
                    "INSERT OR IGNORE INTO puanlar(tarif_id, kullanici_id, puan, tarih) "
                    "VALUES(?,?,?,?)", (tid, uid, puan, bugun)
                )
            
            # Yorumlar
            yorumlar = [
                (1, 2, "Şef Ahmet", "Harika bir pizza tarifi! Tam İtalyan usulü olmuş. 👌", 5),
                (2, 2, "Şef Ahmet", "Sufle tam kıvamında akışkan oldu. Bayıldım! 🍫", 4),
                (3, 2, "Şef Ahmet", "Annemin çorbası gibi, çok lezzetli ve besleyici.", 5),
                (5, 2, "Şef Ahmet", "Köri sosu mükemmel, tavsiye ederim. 🌶️", 4),
                (7, 2, "Şef Ahmet", "Cheesecake harika oldu, biraz zaman alıyor ama değer!", 5),
            ]
            for y in yorumlar:
                self.db.execute_update(
                    "INSERT INTO yorumlar(tarif_id, kullanici_id, kullanici_ad, "
                    "metin, puan, tarih) VALUES(?,?,?,?,?,?)",
                    (*y, bugun)
                )
            
            # Favoriler
            for tid in [1, 3, 5, 7]:
                self.db.execute_update(
                    "INSERT OR IGNORE INTO favoriler(kullanici_id, tarif_id) "
                    "VALUES(2,?)", (tid,)
                )
            
            # Favori sayılarını güncelle
            self.db.execute_update("""
                UPDATE tarifler SET favori_sayisi = (
                    SELECT COUNT(*) FROM favoriler WHERE tarif_id = tarifler.id
                )
            """)
            
            print(f"   ✅ 8 tarif, {len(malzemeler)} malzeme, "
                  f"{len(puan_verileri)} puan, {len(yorumlar)} yorum eklendi")
    
    def check_login(self, username: str, password: str):
        """Giriş kontrolü"""
        if not username or not password:
            return False, "Kullanıcı adı ve şifre gerekli!", None
        
        # Kullanıcıyı bul
        kullanici = self.db.get_kullanici_by_name(username.strip())
        
        if not kullanici:
            return False, "Kullanıcı bulunamadı!", None
        
        # Şifre kontrolü
        sifre_hash = hashlib.sha256(password.encode()).hexdigest()
        
        if kullanici.get('sifre_hash'):
            # Şifreli kullanıcı
            if sifre_hash != kullanici['sifre_hash']:
                return False, "Hatalı şifre!", None
        else:
            # Şifresiz kullanıcı (eski sistem) - sadece admin123 ile giriş
            admin_hash = hashlib.sha256("admin123".encode()).hexdigest()
            if sifre_hash != admin_hash:
                return False, "Şifre gerekli! Varsayılan şifreyi deneyin.", None
        
        # Başarılı giriş
        kullanici_obj = Kullanici(
            kullanici_id=kullanici['id'],
            ad=kullanici['ad'],
            email=kullanici.get('email', ''),
            rol=kullanici.get('rol', 'kullanici'),
            profil_resmi=kullanici.get('profil_resmi', ''),
            biyografi=kullanici.get('biyografi', ''),
            sifre_hash=kullanici.get('sifre_hash', '')
        )
        
        # Son giriş tarihini güncelle
        simdi = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        try:
            self.db.execute_update(
                "UPDATE kullanicilar SET son_giris=? WHERE id=?",
                (simdi, kullanici['id'])
            )
        except:
            pass  # son_giris sütunu yoksa hata verme
        
        return True, f"Hoş geldin {kullanici['ad']}! 👋", kullanici_obj


def main():
    # High DPI desteği
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    app.setFont(QFont("Segoe UI", 10))
    
    # Uygulama stili
    app.setStyleSheet(f"""
        QToolTip {{
            background: {Theme.DARK['card']};
            color: {Theme.DARK['text']};
            border: 1px solid {Theme.DARK['border']};
            padding: 6px;
            border-radius: 6px;
            font-size: 12px;
        }}
        QMessageBox {{
            background: {Theme.DARK['card']};
        }}
        QMessageBox QLabel {{
            color: {Theme.DARK['text']};
            font-size: 13px;
        }}
    """)
    
    try:
        # Sistemi başlat
        print("=" * 50)
        print("  🍳  GourmetOS Ultimate v2.0")
        print("  Yemek Tarif Yönetim Sistemi")
        print("=" * 50)
        
        sistem = GourmetOSApp()
        
        # Login döngüsü
        while True:
            login = LoginDialog(sistem.check_login, sistem.db)
            
            if login.exec_() == LoginDialog.Accepted:
                if hasattr(login, 'user_data') and login.user_data:
                    user = login.user_data
                    print(f"\n✅ Giriş başarılı: {user.ad} ({user.rol})")
                    
                    window = MainWindow(sistem, user)
                    window.show()
                    return_code = app.exec_()
                    
                    print("\n👋 GourmetOS kapatılıyor...")
                    break
            else:
                print("\n❌ Giriş iptal edildi.")
                return_code = 0
                break
        
        sys.exit(return_code)
        
    except Exception as e:
        print(f"\n❌ Kritik Hata: {e}")
        QMessageBox.critical(
            None, 
            "❌ Kritik Hata",
            f"Uygulama başlatılamadı:\n\n{str(e)}\n\n"
            f"Lütfen 'data/gourmetos.db' dosyasını silip tekrar deneyin."
        )
        sys.exit(1)


if __name__ == "__main__":
    main()