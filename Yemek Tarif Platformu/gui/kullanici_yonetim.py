from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QAbstractItemView, QLineEdit, QPushButton,
                             QFormLayout, QMessageBox, QComboBox, QTextEdit,
                             QGroupBox, QCheckBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFont
from datetime import date
import hashlib
from gui.styles import Theme, Styles


class KullaniciYonetimPage(QWidget):
    kullanici_guncellendi = pyqtSignal()
    
    def __init__(self, s):
        super().__init__()
        self.s = s
        self.st = Styles()
        self.secili_kullanici_id = None
        self._ui()
        self.load()
    
    def _ui(self):
        l = QHBoxLayout(self)
        l.setContentsMargins(24, 24, 24, 24)
        l.setSpacing(20)
        
        # SOL - KULLANICI FORMU
        sol = QFrame()
        sol.setStyleSheet(self.st.card)
        sol.setFixedWidth(420)
        sl = QVBoxLayout(sol)
        sl.setContentsMargins(20, 20, 20, 20)
        sl.setSpacing(15)
        
        baslik = QLabel("👤 Kullanıcı Yönetimi")
        baslik.setStyleSheet(
            f"color:{Theme.DARK['text']};font-size:18px;font-weight:900;"
        )
        sl.addWidget(baslik)
        
        # Form
        self.form_grup = QGroupBox("Kullanıcı Bilgileri")
        self.form_grup.setStyleSheet(self.st.group)
        f = QFormLayout()
        f.setSpacing(10)
        
        self.u_ad = QLineEdit()
        self.u_ad.setPlaceholderText("Ad Soyad")
        self.u_ad.setStyleSheet(self.st.input())
        f.addRow("👤 Ad:", self.u_ad)
        
        self.u_mail = QLineEdit()
        self.u_mail.setPlaceholderText("ornek@mail.com")
        self.u_mail.setStyleSheet(self.st.input())
        f.addRow("📧 Email:", self.u_mail)
        
        self.u_sifre = QLineEdit()
        self.u_sifre.setPlaceholderText("En az 4 karakter (boş: değişmez)")
        self.u_sifre.setEchoMode(QLineEdit.Password)
        self.u_sifre.setStyleSheet(self.st.input())
        f.addRow("🔒 Şifre:", self.u_sifre)
        
        self.u_rol = QComboBox()
        self.u_rol.addItems(["kullanici", "admin"])
        self.u_rol.setStyleSheet(self.st.input())
        f.addRow("🔑 Rol:", self.u_rol)
        
        self.u_bio = QTextEdit()
        self.u_bio.setPlaceholderText("Kullanıcı biyografisi...")
        self.u_bio.setMaximumHeight(80)
        self.u_bio.setStyleSheet(self.st.input())
        f.addRow("📝 Biyografi:", self.u_bio)
        
        self.u_aktif = QCheckBox("Aktif Kullanıcı")
        self.u_aktif.setChecked(True)
        self.u_aktif.setStyleSheet(
            f"color:{Theme.DARK['text']};font-size:13px;"
        )
        f.addRow("", self.u_aktif)
        
        self.form_grup.setLayout(f)
        sl.addWidget(self.form_grup)
        
        # Butonlar
        btn_layout = QHBoxLayout()
        
        self.ekle_btn = QPushButton("✅ Ekle")
        self.ekle_btn.setStyleSheet(self.st.btn_success())
        self.ekle_btn.clicked.connect(self._ekle)
        self.ekle_btn.setCursor(Qt.PointingHandCursor)
        btn_layout.addWidget(self.ekle_btn)
        
        self.guncelle_btn = QPushButton("💾 Güncelle")
        self.guncelle_btn.setStyleSheet(self.st.btn_primary())
        self.guncelle_btn.clicked.connect(self._guncelle)
        self.guncelle_btn.setCursor(Qt.PointingHandCursor)
        self.guncelle_btn.setEnabled(False)
        btn_layout.addWidget(self.guncelle_btn)
        
        sl.addLayout(btn_layout)
        
        self.temizle_btn = QPushButton("🔄 Formu Temizle")
        self.temizle_btn.setStyleSheet(self.st.btn_outline())
        self.temizle_btn.clicked.connect(self._form_temizle)
        self.temizle_btn.setCursor(Qt.PointingHandCursor)
        sl.addWidget(self.temizle_btn)
        
        sl.addStretch()
        l.addWidget(sol)
        
        # SAĞ - KULLANICI LİSTESİ
        sag = QFrame()
        sag.setStyleSheet(self.st.card)
        sgl = QVBoxLayout(sag)
        sgl.setContentsMargins(16, 16, 16, 16)
        sgl.setSpacing(12)
        
        sag_baslik = QLabel("👥 Kayıtlı Kullanıcılar")
        sag_baslik.setStyleSheet(
            f"color:{Theme.DARK['text']};font-size:16px;font-weight:800;"
        )
        sgl.addWidget(sag_baslik)
        
        # Arama
        self.srch = QLineEdit()
        self.srch.setPlaceholderText("🔍 Kullanıcı ara...")
        self.srch.setStyleSheet(self.st.search("100%"))
        self.srch.textChanged.connect(self._filter)
        sgl.addWidget(self.srch)
        
        # Tablo
        self.tbl = QTableWidget()
        self.tbl.setColumnCount(8)
        self.tbl.setHorizontalHeaderLabels([
            "ID", "AD", "EMAIL", "ROL", "KAYIT", "SON GİRİŞ", 
            "TARİF", "DURUM"
        ])
        self.tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tbl.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)
        self.tbl.setColumnWidth(0, 45)
        self.tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl.setAlternatingRowColors(True)
        self.tbl.verticalHeader().setVisible(False)
        self.tbl.setShowGrid(False)
        self.tbl.setStyleSheet(self.st.table)
        self.tbl.clicked.connect(self._kullanici_sec)
        sgl.addWidget(self.tbl)
        
        # İstatistik
        self.istatistik_label = QLabel()
        self.istatistik_label.setStyleSheet(
            f"color:{Theme.DARK['text_secondary']};font-size:12px;padding:8px;"
        )
        sgl.addWidget(self.istatistik_label)
        
        l.addWidget(sag)
    
    def _form_temizle(self):
        self.u_ad.clear()
        self.u_mail.clear()
        self.u_sifre.clear()
        self.u_rol.setCurrentIndex(0)
        self.u_bio.clear()
        self.u_aktif.setChecked(True)
        self.secili_kullanici_id = None
        self.ekle_btn.setEnabled(True)
        self.guncelle_btn.setEnabled(False)
    
    def _ekle(self):
        ad = self.u_ad.text().strip()
        mail = self.u_mail.text().strip().lower()
        sifre = self.u_sifre.text()
        rol = self.u_rol.currentText()
        biyografi = self.u_bio.toPlainText().strip()
        aktif = self.u_aktif.isChecked()
        
        if not ad:
            self._msg("❌ Ad Soyad gerekli!", "err")
            return
        if len(sifre) < 4:
            self._msg("❌ Şifre en az 4 karakter olmalı!", "err")
            return
        
        # Kullanıcı adı kontrolü
        mevcut = self.s.db.execute_query(
            "SELECT id FROM kullanicilar WHERE ad=?", (ad,)
        )
        if mevcut:
            self._msg("❌ Bu kullanıcı adı zaten kullanılıyor!", "err")
            return
        
        # Email kontrolü
        if mail:
            mevcut_mail = self.s.db.execute_query(
                "SELECT id FROM kullanicilar WHERE email=?", (mail,)
            )
            if mevcut_mail:
                self._msg("❌ Bu email adresi zaten kullanılıyor!", "err")
                return
        
        try:
            mid = self.s.db.execute_query(
                "SELECT MAX(id) as m FROM kullanicilar"
            )[0]['m'] or 0
            nid = mid + 1
            sifre_hash = hashlib.sha256(sifre.encode()).hexdigest()
            bugun = date.today().strftime('%Y-%m-%d')
            
            self.s.db.execute_update(
                "INSERT INTO kullanicilar(id, ad, email, sifre_hash, rol, "
                "profil_resmi, biyografi, kayit_tarihi, aktif) "
                "VALUES(?,?,?,?,?,?,?,?,?)",
                (nid, ad, mail, sifre_hash, rol, '', biyografi, bugun, 
                 1 if aktif else 0)
            )
            
            self._msg(f"✅ '{ad}' başarıyla eklendi! ID: {nid}", "ok")
            self._form_temizle()
            self.load()
            self.kullanici_guncellendi.emit()
            
        except Exception as ex:
            self._msg(f"❌ Hata: {str(ex)}", "err")
    
    def _guncelle(self):
        if not self.secili_kullanici_id:
            return
        
        ad = self.u_ad.text().strip()
        mail = self.u_mail.text().strip().lower()
        sifre = self.u_sifre.text()
        rol = self.u_rol.currentText()
        biyografi = self.u_bio.toPlainText().strip()
        aktif = self.u_aktif.isChecked()
        
        if not ad:
            self._msg("❌ Ad Soyad gerekli!", "err")
            return
        
        # Email kontrolü (kendi email'i hariç)
        if mail:
            mevcut_mail = self.s.db.execute_query(
                "SELECT id FROM kullanicilar WHERE email=? AND id!=?",
                (mail, self.secili_kullanici_id)
            )
            if mevcut_mail:
                self._msg("❌ Bu email adresi başka bir kullanıcıda var!", "err")
                return
        
        try:
            if sifre:
                # Şifre değişecek
                if len(sifre) < 4:
                    self._msg("❌ Şifre en az 4 karakter olmalı!", "err")
                    return
                sifre_hash = hashlib.sha256(sifre.encode()).hexdigest()
                self.s.db.execute_update(
                    "UPDATE kullanicilar SET ad=?, email=?, sifre_hash=?, "
                    "rol=?, biyografi=?, aktif=? WHERE id=?",
                    (ad, mail, sifre_hash, rol, biyografi, 
                     1 if aktif else 0, self.secili_kullanici_id)
                )
            else:
                # Şifre değişmeyecek
                self.s.db.execute_update(
                    "UPDATE kullanicilar SET ad=?, email=?, rol=?, "
                    "biyografi=?, aktif=? WHERE id=?",
                    (ad, mail, rol, biyografi, 
                     1 if aktif else 0, self.secili_kullanici_id)
                )
            
            self._msg(f"✅ '{ad}' güncellendi!", "ok")
            self._form_temizle()
            self.load()
            self.kullanici_guncellendi.emit()
            
        except Exception as ex:
            self._msg(f"❌ Hata: {str(ex)}", "err")
    
    def _kullanici_sec(self):
        r = self.tbl.currentRow()
        if r < 0:
            return
        
        try:
            kid = int(self.tbl.item(r, 0).text())
        except:
            return
        
        kullanici = self.s.db.get_kullanici_by_id(kid)
        if not kullanici:
            return
        
        self.secili_kullanici_id = kid
        self.u_ad.setText(kullanici['ad'])
        self.u_mail.setText(kullanici.get('email', ''))
        self.u_sifre.clear()
        self.u_rol.setCurrentText(kullanici.get('rol', 'kullanici'))
        self.u_bio.setText(kullanici.get('biyografi', ''))
        self.u_aktif.setChecked(kullanici.get('aktif', 1) == 1)
        
        self.ekle_btn.setEnabled(False)
        self.guncelle_btn.setEnabled(True)
    
    def load(self):
        kullanicilar = self.s.db.execute_query("""
            SELECT k.*, 
                   (SELECT COUNT(*) FROM tarifler WHERE ekleyen_id=k.id) as tarif_sayisi,
                   (SELECT COUNT(*) FROM yorumlar WHERE kullanici_id=k.id) as yorum_sayisi
            FROM kullanicilar k 
            ORDER BY k.id
        """)
        
        self.tbl.setRowCount(len(kullanicilar))
        self.istatistik_label.setText(
            f"Toplam: {len(kullanicilar)} kullanıcı | "
            f"Aktif: {sum(1 for k in kullanicilar if k['aktif'])} | "
            f"Admin: {sum(1 for k in kullanicilar if k['rol']=='admin')}"
        )
        
        for r, k in enumerate(kullanicilar):
            items = [
                QTableWidgetItem(str(k['id'])),
                QTableWidgetItem(k['ad']),
                QTableWidgetItem(k.get('email', '-')),
                QTableWidgetItem(k['rol'].title()),
                QTableWidgetItem(k['kayit_tarihi']),
                QTableWidgetItem(k.get('son_giris', '-')[:16] if k.get('son_giris') else '-'),
                QTableWidgetItem(str(k['tarif_sayisi'])),
                QTableWidgetItem("✅ Aktif" if k['aktif'] else "❌ Pasif")
            ]
            
            # Renklendirme
            if k['rol'] == 'admin':
                items[3].setForeground(QColor(Theme.DARK['danger']))
            if not k['aktif']:
                items[7].setForeground(QColor(Theme.DARK['text_sub']))
            
            for c, i in enumerate(items):
                i.setTextAlignment(Qt.AlignCenter)
                if c == 1:
                    i.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                self.tbl.setItem(r, c, i)
    
    def _filter(self):
        a = self.srch.text().lower()
        for r in range(self.tbl.rowCount()):
            show = not a
            if a:
                for c in [1, 2]:
                    i = self.tbl.item(r, c)
                    if i and a in i.text().lower():
                        show = True
                        break
            self.tbl.setRowHidden(r, not show)
    
    def _msg(self, m, t="ok"):
        msg = QMessageBox(self)
        msg.setWindowTitle({"ok": "✅ Başarılı", "err": "❌ Hata", 
                           "warn": "⚠️ Uyarı"}.get(t, ""))
        msg.setText(m)
        if t == "ok":
            msg.setStyleSheet(self.st.notif_ok)
        elif t == "err":
            msg.setStyleSheet(self.st.notif_err)
        else:
            msg.setStyleSheet(self.st.notif_warn)
        msg.exec_()