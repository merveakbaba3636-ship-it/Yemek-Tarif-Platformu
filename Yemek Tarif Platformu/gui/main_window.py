from PyQt5.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                             QFrame, QLabel, QPushButton, QStackedWidget, QMessageBox)
from PyQt5.QtCore import Qt, QTimer, QSize
from PyQt5.QtGui import QFont, QIcon, QPixmap
from datetime import datetime
from gui.styles import Theme, Styles
from gui.dashboard import DashboardPage
from gui.tarif_ekle import TarifEklePage
from gui.tarif_detay import TarifDetayPage
from gui.kullanici_yonetim import KullaniciYonetimPage
from gui.favorilerim import FavorilerimPage
from gui.profil import ProfilPage


class SideBtn(QPushButton):
    def __init__(self, icon, text):
        super().__init__(f"  {icon}  {text}")
        self.setCheckable(True)
        self.setFixedHeight(48)
        self.setCursor(Qt.PointingHandCursor)
        self.setChecked(False)
    
    def setChecked(self, v):
        super().setChecked(v)
        if v:
            self.setStyleSheet(
                f"background: {Theme.DARK['accent_light']};"
                f"color: {Theme.DARK['accent']};"
                f"border:none;border-radius:10px;text-align:left;padding-left:20px;"
                f"font-size:14px;font-weight:700;margin:2px 16px;"
            )
        else:
            self.setStyleSheet(
                "background:transparent;"
                f"color: {Theme.DARK['text_secondary']};"
                f"border:none;border-radius:10px;text-align:left;padding-left:20px;"
                f"font-size:14px;font-weight:500;margin:2px 16px;"
            )


class MainWindow(QMainWindow):
    def __init__(self, sistem, user):
        super().__init__()
        self.sistem = sistem
        self.user = user
        self.setWindowTitle("GourmetOS Ultimate")
        self.setMinimumSize(1400, 850)
        self.setStyleSheet(f"QMainWindow{{background: {Theme.DARK['bg']};}}")
        
        # Ana widget
        c = QWidget()
        self.setCentralWidget(c)
        ml = QHBoxLayout(c)
        ml.setContentsMargins(0, 0, 0, 0)
        ml.setSpacing(0)
        
        # SIDEBAR
        sb = QFrame()
        sb.setFixedWidth(280)
        sb.setStyleSheet(
            f"background: {Theme.DARK['sidebar']};"
            f"border-right:2px solid {Theme.DARK['border']};"
        )
        sl = QVBoxLayout(sb)
        sl.setContentsMargins(0, 0, 0, 16)
        sl.setSpacing(4)
        
        # Logo alanı
        logo = QFrame()
        logo.setFixedHeight(90)
        logo.setStyleSheet(
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, "
            f"stop:0 {Theme.DARK['accent']}, stop:1 #FF8DB5);"
        )
        ll = QVBoxLayout(logo)
        ll.setContentsMargins(24, 16, 24, 16)
        l1 = QLabel("🍳  GourmetOS")
        l1.setStyleSheet("color:#fff;font-size:22px;font-weight:900;background:transparent;")
        ll.addWidget(l1)
        l2 = QLabel("Ultimate Edition v2.0")
        l2.setStyleSheet("color:rgba(255,255,255,0.8);font-size:11px;background:transparent;")
        ll.addWidget(l2)
        sl.addWidget(logo)
        sl.addSpacing(16)
        
        # Navigasyon butonları
        self.nav = []
        self.pages = {}
        
        # Temel sayfalar (herkese açık)
        items = [
            ("📊", "Dashboard", 0),
            ("➕", "Tarif Ekle", 1),
            ("📖", "Tarif Detay", 2),
        ]
        
        # Admin sayfası
        if self.user.is_admin():
            items.append(("👥", "Kullanıcı Yönetimi", 3))
        
        # Kullanıcı sayfaları
        items.extend([
            ("❤️", "Favorilerim", 4),
            ("👤", "Profilim", 5),
        ])
        
        for icon, name, idx in items:
            b = SideBtn(icon, name)
            b.clicked.connect(lambda _, m=name: self.go(m))
            sl.addWidget(b)
            self.nav.append(b)
        
        sl.addStretch()
        
        # Kullanıcı bilgisi
        uf = QFrame()
        uf.setStyleSheet(
            f"background: {Theme.DARK['card']};"
            f"border:1px solid {Theme.DARK['border']};"
            f"border-radius:12px;margin:12px;padding:16px;"
        )
        ul = QVBoxLayout(uf)
        ul.setSpacing(4)
        
        user_label = QLabel(f"👤 {self.user.ad}")
        user_label.setStyleSheet(f"color:{Theme.DARK['text']};font-size:14px;font-weight:700;")
        ul.addWidget(user_label)
        
        role_label = QLabel(f"{'🔑' if self.user.is_admin() else '👤'} {self.user.rol.title()}")
        role_label.setStyleSheet(
            f"color:{Theme.DARK['accent'] if self.user.is_admin() else Theme.DARK['text_secondary']};"
            f"font-size:12px;"
        )
        ul.addWidget(role_label)
        
        sl.addWidget(uf)
        
        # Çıkış butonu
        ck = QPushButton("🚪  Çıkış Yap")
        ck.setStyleSheet(
            f"background:transparent;color:{Theme.DARK['danger']};"
            f"border:none;padding:12px 24px;font-size:13px;font-weight:600;"
            f"text-align:left;"
        )
        ck.clicked.connect(self._cikis)
        ck.setCursor(Qt.PointingHandCursor)
        sl.addWidget(ck)
        
        # Saat
        self.clk = QLabel()
        self.clk.setAlignment(Qt.AlignCenter)
        self.clk.setStyleSheet(
            f"color:{Theme.DARK['text_sub']};font-size:11px;"
            f"padding:8px;background:transparent;"
        )
        sl.addWidget(self.clk)
        
        ml.addWidget(sb)
        
        # İÇERİK ALANI
        ic = QWidget()
        il = QVBoxLayout(ic)
        il.setContentsMargins(0, 0, 0, 0)
        il.setSpacing(0)
        
        # Üst bar
        top = QFrame()
        top.setFixedHeight(60)
        top.setStyleSheet(
            f"background: {Theme.DARK['bg']};"
            f"border-bottom:2px solid {Theme.DARK['border']};"
        )
        tl = QHBoxLayout(top)
        tl.setContentsMargins(28, 0, 28, 0)
        
        self.ptitle = QLabel("Dashboard")
        self.ptitle.setStyleSheet(
            f"color:{Theme.DARK['text']};font-size:20px;font-weight:900;"
        )
        tl.addWidget(self.ptitle)
        tl.addStretch()
        
        # Bildirim simgesi
        self.bildirim_label = QLabel("🔔")
        self.bildirim_label.setStyleSheet("font-size:22px;")
        tl.addWidget(self.bildirim_label)
        
        il.addWidget(top)
        
        # Stack widget
        self.stack = QStackedWidget()
        
        # Sayfaları oluştur
        self.dash = DashboardPage(self.sistem)
        self.ekle = TarifEklePage(self.sistem, self.user)
        self.detay = TarifDetayPage(self.sistem, self.user)
        
        self.stack.addWidget(self.dash)    # 0
        self.stack.addWidget(self.ekle)    # 1
        self.stack.addWidget(self.detay)   # 2
        
        if self.user.is_admin():
            self.ku = KullaniciYonetimPage(self.sistem)
            self.stack.addWidget(self.ku)  # 3
        
        self.fav = FavorilerimPage(self.sistem, self.user)
        self.prof = ProfilPage(self.sistem, self.user)
        
        self.stack.addWidget(self.fav)     # 4 (veya 3)
        self.stack.addWidget(self.prof)    # 5 (veya 4)
        
        il.addWidget(self.stack)
        ml.addWidget(ic)
        
        # Başlangıç sayfası
        self.go("Dashboard")
        
        # Saat güncelleme
        t = QTimer(self)
        t.timeout.connect(self._saat_guncelle)
        t.start(1000)
        self._saat_guncelle()
    
    def _saat_guncelle(self):
        simdi = datetime.now()
        self.clk.setText(simdi.strftime("🕐 %d.%m.%Y\n%H:%M:%S"))
    
    def go(self, p):
        # Sayfa indeksleri
        if self.user.is_admin():
            idx = {
                "Dashboard": 0, "Tarif Ekle": 1, "Tarif Detay": 2,
                "Kullanıcı Yönetimi": 3, "Favorilerim": 4, "Profilim": 5
            }
        else:
            idx = {
                "Dashboard": 0, "Tarif Ekle": 1, "Tarif Detay": 2,
                "Favorilerim": 3, "Profilim": 4
            }
        
        i = idx.get(p, 0)
        self.stack.setCurrentIndex(i)
        self.ptitle.setText(p)
        
        # Sayfaları yenile
        if p == "Dashboard":
            self.dash.refresh()
        elif p == "Favorilerim":
            self.fav.load()
        
        # Nav butonları güncelle
        for b in self.nav:
            b.setChecked(p in b.text())
    
    def _cikis(self):
        reply = QMessageBox.question(
            self, "Çıkış",
            "GourmetOS'tan çıkmak istediğinize emin misiniz?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()
    
    def closeEvent(self, event):
        # Son giriş tarihini güncelle
        try:
            simdi = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self.sistem.db.execute_update(
                "UPDATE kullanicilar SET son_giris=? WHERE id=?",
                (simdi, self.user.id)
            )
        except:
            pass
        event.accept()