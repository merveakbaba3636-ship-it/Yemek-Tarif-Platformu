from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton,
                             QStackedWidget, QWidget, QMessageBox, QHBoxLayout)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QPalette
from gui.styles import Theme, Styles
from backend.models import Kullanici
import hashlib
from datetime import date


class LoginDialog(QDialog):
    def __init__(self, check_fn, db=None):
        super().__init__()
        self.check_fn = check_fn
        self.db = db
        self.s = Styles()
        self.setWindowTitle("GourmetOS Ultimate - Giriş")
        self.setFixedSize(440, 560)
        self.setStyleSheet(f"background:{Theme.DARK['bg']};")
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        
        # Ana layout
        ml = QVBoxLayout(self)
        ml.setContentsMargins(0, 0, 0, 0)
        
        self.stack = QStackedWidget()
        self.stack.addWidget(self._login_page())
        self.stack.addWidget(self._register_page())
        ml.addWidget(self.stack)
        
        # Animasyon için
        self.animation = None
    
    def _login_page(self):
        p = QWidget()
        l = QVBoxLayout(p)
        l.setContentsMargins(50, 40, 50, 30)
        l.setSpacing(15)
        
        # Logo
        logo = QLabel("🍳")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("font-size:64px;")
        l.addWidget(logo)
        
        # Başlık
        t = QLabel("GourmetOS")
        t.setAlignment(Qt.AlignCenter)
        t.setStyleSheet(f"color:{Theme.DARK['text']};font-size:32px;font-weight:900;"
                       f"background:transparent;")
        l.addWidget(t)
        
        st = QLabel("Ultimate Edition")
        st.setAlignment(Qt.AlignCenter)
        st.setStyleSheet(f"color:{Theme.DARK['accent']};font-size:13px;"
                        f"background:transparent;font-weight:600;")
        l.addWidget(st)
        l.addSpacing(20)
        
        # Kullanıcı adı
        self.uname = QLineEdit()
        self.uname.setPlaceholderText("👤 Kullanıcı Adı")
        self.uname.setStyleSheet(self.s.input())
        self.uname.setMinimumHeight(45)
        l.addWidget(self.uname)
        
        # Şifre
        self.upass = QLineEdit()
        self.upass.setPlaceholderText("🔒 Şifre")
        self.upass.setEchoMode(QLineEdit.Password)
        self.upass.setStyleSheet(self.s.input())
        self.upass.setMinimumHeight(45)
        self.upass.returnPressed.connect(self._do_login)
        l.addWidget(self.upass)
        
        # Hata mesajı
        self.err = QLabel("")
        self.err.setStyleSheet("color:#FF6B6B;font-size:12px;background:transparent;"
                              "padding:5px;min-height:25px;")
        self.err.setAlignment(Qt.AlignCenter)
        l.addWidget(self.err)
        
        # Giriş butonu
        b = QPushButton("🔑 GİRİŞ YAP")
        b.setStyleSheet(self.s.btn_primary(True))
        b.setMinimumHeight(50)
        b.clicked.connect(self._do_login)
        b.setCursor(Qt.PointingHandCursor)
        l.addWidget(b)
        
        # Kayıt ol
        r = QPushButton("📝 Yeni Hesap Oluştur")
        r.setStyleSheet(f"background:transparent;color:{Theme.DARK['accent']};"
                       f"border:2px solid {Theme.DARK['accent']};border-radius:8px;"
                       f"font-size:13px;font-weight:700;padding:10px;")
        r.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        r.setCursor(Qt.PointingHandCursor)
        r.setMinimumHeight(45)
        l.addWidget(r)
        
        # Kapat
        x = QPushButton("❌ Kapat")
        x.setStyleSheet(f"background:transparent;color:{Theme.DARK['text_sub']};"
                       f"border:none;font-size:11px;")
        x.clicked.connect(self.reject)
        x.setCursor(Qt.PointingHandCursor)
        l.addWidget(x)
        
        return p
    
    def _register_page(self):
        p = QWidget()
        l = QVBoxLayout(p)
        l.setContentsMargins(50, 35, 50, 30)
        l.setSpacing(12)
        
        logo = QLabel("📝")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("font-size:48px;")
        l.addWidget(logo)
        
        t = QLabel("Yeni Hesap Oluştur")
        t.setAlignment(Qt.AlignCenter)
        t.setStyleSheet(f"color:{Theme.DARK['text']};font-size:24px;font-weight:900;")
        l.addWidget(t)
        l.addSpacing(10)
        
        self.rname = QLineEdit()
        self.rname.setPlaceholderText("👤 Ad Soyad")
        self.rname.setStyleSheet(self.s.input())
        self.rname.setMinimumHeight(45)
        l.addWidget(self.rname)
        
        self.rmail = QLineEdit()
        self.rmail.setPlaceholderText("📧 E-Mail (opsiyonel)")
        self.rmail.setStyleSheet(self.s.input())
        self.rmail.setMinimumHeight(45)
        l.addWidget(self.rmail)
        
        self.rpass = QLineEdit()
        self.rpass.setPlaceholderText("🔒 Şifre (en az 4 karakter)")
        self.rpass.setEchoMode(QLineEdit.Password)
        self.rpass.setStyleSheet(self.s.input())
        self.rpass.setMinimumHeight(45)
        l.addWidget(self.rpass)
        
        self.rpass2 = QLineEdit()
        self.rpass2.setPlaceholderText("🔒 Şifre Tekrar")
        self.rpass2.setEchoMode(QLineEdit.Password)
        self.rpass2.setStyleSheet(self.s.input())
        self.rpass2.setMinimumHeight(45)
        l.addWidget(self.rpass2)
        
        self.rerr = QLabel("")
        self.rerr.setStyleSheet("color:#FF6B6B;font-size:12px;background:transparent;"
                               "padding:5px;min-height:25px;")
        self.rerr.setAlignment(Qt.AlignCenter)
        l.addWidget(self.rerr)
        
        b = QPushButton("✅ KAYIT OL")
        b.setStyleSheet(self.s.btn_success(True))
        b.setMinimumHeight(50)
        b.clicked.connect(self._do_register)
        b.setCursor(Qt.PointingHandCursor)
        l.addWidget(b)
        
        back = QPushButton("⬅️ Girişe Dön")
        back.setStyleSheet(f"background:transparent;color:{Theme.DARK['accent']};"
                          f"border:2px solid {Theme.DARK['accent']};border-radius:8px;"
                          f"font-size:13px;font-weight:700;padding:10px;")
        back.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        back.setCursor(Qt.PointingHandCursor)
        back.setMinimumHeight(45)
        l.addWidget(back)
        
        return p
    
    def _do_login(self):
        u = self.uname.text().strip()
        p = self.upass.text()
        
        if not u or not p:
            self.err.setText("❌ Kullanıcı adı ve şifre gerekli!")
            return
        
        ok, msg, user_data = self.check_fn(u, p)
        if ok:
            self.user_data = user_data
            self.accept()
        else:
            self.err.setText(f"❌ {msg}")
    
    def _do_register(self):
        n = self.rname.text().strip()
        e = self.rmail.text().strip().lower()
        p = self.rpass.text()
        p2 = self.rpass2.text()
        
        if not n:
            self.rerr.setText("❌ Ad Soyad gerekli!")
            return
        if len(p) < 4:
            self.rerr.setText("❌ Şifre en az 4 karakter olmalı!")
            return
        if p != p2:
            self.rerr.setText("❌ Şifreler eşleşmiyor!")
            return
        
        # Email kontrolü
        if e:
            mevcut = self.db.execute_query("SELECT id FROM kullanicilar WHERE email=?", (e,))
            if mevcut:
                self.rerr.setText("❌ Bu email zaten kayıtlı!")
                return
        
        # Kullanıcı adı kontrolü
        mevcut = self.db.execute_query("SELECT id FROM kullanicilar WHERE ad=?", (n,))
        if mevcut:
            self.rerr.setText("❌ Bu kullanıcı adı alınmış!")
            return
        
        try:
            mid = self.db.execute_query("SELECT MAX(id) as m FROM kullanicilar")[0]['m'] or 0
            h = hashlib.sha256(p.encode()).hexdigest()
            bugun = date.today().strftime('%Y-%m-%d')
            
            self.db.execute_update(
                "INSERT INTO kullanicilar(id,ad,email,sifre_hash,rol,kayit_tarihi) "
                "VALUES(?,?,?,?,?,?)",
                (mid+1, n, e, h, 'kullanici', bugun)
            )
            
            QMessageBox.information(
                self, "✅ Başarılı",
                "Kayıt başarıyla tamamlandı!\nGiriş yapabilirsiniz."
            )
            self.stack.setCurrentIndex(0)
            self.uname.setText(n)
            self.upass.clear()
            self.rname.clear()
            self.rmail.clear()
            self.rpass.clear()
            self.rpass2.clear()
            
        except Exception as ex:
            self.rerr.setText(f"❌ Kayıt başarısız: {str(ex)}")