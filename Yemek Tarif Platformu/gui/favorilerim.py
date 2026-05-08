from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QAbstractItemView, QPushButton, QMessageBox, QLineEdit)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFont
from gui.styles import Theme, Styles


class FavorilerimPage(QWidget):
    favori_silindi = pyqtSignal()
    
    def __init__(self, s, user):
        super().__init__()
        self.s = s
        self.user = user
        self.st = Styles()
        self._ui()
        self.load()
    
    def _ui(self):
        l = QVBoxLayout(self)
        l.setContentsMargins(30, 30, 30, 30)
        l.setSpacing(20)
        
        # Başlık alanı
        baslik_layout = QHBoxLayout()
        
        baslik = QLabel("❤️ Favori Tariflerim")
        baslik.setStyleSheet(
            f"color:{Theme.DARK['text']};font-size:24px;font-weight:900;"
        )
        baslik_layout.addWidget(baslik)
        baslik_layout.addStretch()
        
        # Yenile butonu
        yenile_btn = QPushButton("🔄 Yenile")
        yenile_btn.setStyleSheet(self.st.btn_primary())
        yenile_btn.clicked.connect(self.load)
        yenile_btn.setCursor(Qt.PointingHandCursor)
        yenile_btn.setFixedWidth(120)
        baslik_layout.addWidget(yenile_btn)
        
        l.addLayout(baslik_layout)
        
        # Bilgi etiketi
        self.bilgi_label = QLabel()
        self.bilgi_label.setStyleSheet(
            f"color:{Theme.DARK['text_secondary']};font-size:13px;"
            f"background:{Theme.DARK['card_hover']};border-radius:8px;padding:10px;"
        )
        l.addWidget(self.bilgi_label)
        
        # Tablo
        self.tbl = QTableWidget()
        self.tbl.setColumnCount(6)
        self.tbl.setHorizontalHeaderLabels([
            "ID", "TARİF ADI", "KATEGORİ", "ZORLUK", "⭐ PUAN", "İŞLEM"
        ])
        self.tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tbl.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)
        self.tbl.setColumnWidth(0, 50)
        self.tbl.horizontalHeader().setSectionResizeMode(4, QHeaderView.Fixed)
        self.tbl.setColumnWidth(4, 80)
        self.tbl.horizontalHeader().setSectionResizeMode(5, QHeaderView.Fixed)
        self.tbl.setColumnWidth(5, 100)
        self.tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl.setAlternatingRowColors(True)
        self.tbl.verticalHeader().setVisible(False)
        self.tbl.setShowGrid(False)
        self.tbl.setStyleSheet(self.st.table)
        self.tbl.setMinimumHeight(400)
        
        # Tıklama olayı - Çıkar butonu için
        self.tbl.cellClicked.connect(self._on_cell_clicked)
        
        l.addWidget(self.tbl)
        
        # Alt butonlar
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)
        
        self.tumunu_kaldir_btn = QPushButton("🗑️  Tüm Favorileri Kaldır")
        self.tumunu_kaldir_btn.setStyleSheet(self.st.btn_danger())
        self.tumunu_kaldir_btn.clicked.connect(self._tumunu_kaldir)
        self.tumunu_kaldir_btn.setCursor(Qt.PointingHandCursor)
        self.tumunu_kaldir_btn.setMinimumHeight(40)
        btn_layout.addWidget(self.tumunu_kaldir_btn)
        
        btn_layout.addStretch()
        
        # İstatistik
        self.istatistik_label = QLabel()
        self.istatistik_label.setStyleSheet(
            f"color:{Theme.DARK['text_sub']};font-size:11px;"
        )
        btn_layout.addWidget(self.istatistik_label)
        
        l.addLayout(btn_layout)
    
    def load(self):
        """Favori tarifleri yükle"""
        try:
            # Eklenme_tarihi sütunu var mı kontrol et
            fav = self.s.db.execute_query("""
                SELECT t.*, f.id as fav_id,
                       COALESCE((SELECT AVG(puan) FROM puanlar WHERE tarif_id=t.id), 0) as op,
                       f.eklenme_tarihi as fav_tarih
                FROM favoriler f 
                JOIN tarifler t ON f.tarif_id = t.id 
                WHERE f.kullanici_id = ?
                ORDER BY f.eklenme_tarihi DESC
            """, (self.user.id,))
        except:
            # eklenme_tarihi yoksa onsuz sorgula
            fav = self.s.db.execute_query("""
                SELECT t.*, f.id as fav_id,
                       COALESCE((SELECT AVG(puan) FROM puanlar WHERE tarif_id=t.id), 0) as op
                FROM favoriler f 
                JOIN tarifler t ON f.tarif_id = t.id 
                WHERE f.kullanici_id = ?
                ORDER BY f.id DESC
            """, (self.user.id,))
        
        # Toplam kalori hesabı
        toplam_kalori = sum(f.get('kalori', 0) for f in fav)
        
        self.tbl.setRowCount(len(fav))
        self.bilgi_label.setText(
            f"📊 Toplam {len(fav)} favori tarifiniz var | "
            f"🔥 Toplam Kalori: {toplam_kalori} kcal"
        )
        
        if len(fav) == 0:
            # Boş tablo mesajı
            self.tbl.setRowCount(1)
            self.tbl.setSpan(0, 0, 1, 6)
            msg_item = QTableWidgetItem("❤️ Henüz favori tarifiniz yok")
            msg_item.setTextAlignment(Qt.AlignCenter)
            msg_item.setForeground(QColor(Theme.DARK['text_sub']))
            font = QFont()
            font.setPointSize(14)
            font.setItalic(True)
            msg_item.setFont(font)
            self.tbl.setItem(0, 0, msg_item)
            self.istatistik_label.setText("")
        else:
            for r, f in enumerate(fav):
                # ID
                id_item = QTableWidgetItem(str(f['id']))
                id_item.setTextAlignment(Qt.AlignCenter)
                id_item.setForeground(QColor(Theme.DARK['text_sub']))
                self.tbl.setItem(r, 0, id_item)
                
                # Tarif adı
                ad_item = QTableWidgetItem(f['ad'])
                ad_item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                font = QFont()
                font.setBold(True)
                ad_item.setFont(font)
                self.tbl.setItem(r, 1, ad_item)
                
                # Kategori
                kat_item = QTableWidgetItem(f['kategori'])
                kat_item.setTextAlignment(Qt.AlignCenter)
                self.tbl.setItem(r, 2, kat_item)
                
                # Zorluk
                zor_item = QTableWidgetItem(f['zorluk'])
                zor_item.setTextAlignment(Qt.AlignCenter)
                if f['zorluk'] == 'Kolay':
                    zor_item.setForeground(QColor(Theme.DARK['success']))
                elif f['zorluk'] == 'Zor':
                    zor_item.setForeground(QColor(Theme.DARK['danger']))
                else:
                    zor_item.setForeground(QColor(Theme.DARK['warning']))
                self.tbl.setItem(r, 3, zor_item)
                
                # Puan
                puan_deger = f['op'] if f['op'] else 0
                puan_item = QTableWidgetItem(f"★ {puan_deger:.1f}")
                puan_item.setTextAlignment(Qt.AlignCenter)
                puan_item.setForeground(QColor(Theme.DARK['warning']))
                font = QFont()
                font.setBold(True)
                puan_item.setFont(font)
                self.tbl.setItem(r, 4, puan_item)
                
                # İşlem butonu
                islem_item = QTableWidgetItem("❌ Çıkar")
                islem_item.setTextAlignment(Qt.AlignCenter)
                islem_item.setForeground(QColor(Theme.DARK['danger']))
                islem_item.setToolTip("Favorilerden çıkarmak için tıklayın")
                font = QFont()
                font.setBold(True)
                islem_item.setFont(font)
                self.tbl.setItem(r, 5, islem_item)
            
            # İstatistik
            kategoriler = {}
            for f in fav:
                kat = f['kategori']
                kategoriler[kat] = kategoriler.get(kat, 0) + 1
            
            self.istatistik_label.setText(
                " | ".join([f"{k}: {v}" for k, v in kategoriler.items()])
            )
    
    def _on_cell_clicked(self, row, col):
        """Hücre tıklama olayı"""
        if col == 5:  # İşlem sütunu (Çıkar)
            self._cikar(row)
        elif col == 1:  # Tarif adı sütunu
            self._tarif_detay_goster(row)
    
    def _tarif_detay_goster(self, r):
        """Tarif detayını göster"""
        if r < 0 or r >= self.tbl.rowCount():
            return
        
        tid_item = self.tbl.item(r, 0)
        if not tid_item:
            return
        
        try:
            tid = int(tid_item.text())
            tarif = self.s.db.get_tarif_by_id(tid)
            
            if tarif:
                mesaj = f"""
                📛 <b>{tarif['ad']}</b>
                
                📂 Kategori: {tarif['kategori']}
                📊 Zorluk: {tarif['zorluk']}
                ⏱️ Süre: {tarif['hazirlama_suresi'] + tarif['pisirme_suresi']} dk
                🍽️ Porsiyon: {tarif['porsiyon']} kişi
                🔥 Kalori: {tarif['kalori']} kcal
                
                📝 <b>Açıklama:</b>
                {tarif['aciklama'] or 'Belirtilmemiş'}
                
                📋 <b>Yapılış:</b>
                {tarif['yapilis'] or 'Belirtilmemiş'}
                """
                
                msg = QMessageBox(self)
                msg.setWindowTitle(f"📖 {tarif['ad']}")
                msg.setText(mesaj)
                msg.setTextFormat(Qt.RichText)
                msg.setStyleSheet(self.st.notif_ok)
                msg.exec_()
                
        except Exception as e:
            print(f"Detay gösterme hatası: {e}")
    
    def _cikar(self, r):
        """Favoriden çıkar"""
        if r < 0 or r >= self.tbl.rowCount():
            return
        
        tid_item = self.tbl.item(r, 0)
        if not tid_item:
            return
        
        try:
            tid = int(tid_item.text())
        except (ValueError, AttributeError):
            return
        
        # Tarif adını al
        tarif_adi = self.tbl.item(r, 1).text() if self.tbl.item(r, 1) else f"ID:{tid}"
        
        # Onay mesajı
        reply = QMessageBox.question(
            self, 
            "❌ Favoriden Çıkar",
            f"<b>'{tarif_adi}'</b> tarifini favorilerden çıkarmak istediğinize emin misiniz?",
            QMessageBox.Yes | QMessageBox.No, 
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                # Favoriden sil
                self.s.db.execute_update(
                    "DELETE FROM favoriler WHERE kullanici_id=? AND tarif_id=?",
                    (self.user.id, tid)
                )
                
                # Favori sayısını güncelle
                self.s.db.execute_update("""
                    UPDATE tarifler 
                    SET favori_sayisi = (
                        SELECT COUNT(*) FROM favoriler WHERE tarif_id = ?
                    ) 
                    WHERE id = ?
                """, (tid, tid))
                
                # Görüntülenmeyi güncelle (opsiyonel)
                self.s.db.execute_update(
                    "UPDATE tarifler SET goruntulenme = MAX(0, goruntulenme - 1) WHERE id=?",
                    (tid,)
                )
                
                # Sinyal gönder
                self.favori_silindi.emit()
                
                # Tabloyu yenile
                self.load()
                
                # Başarılı mesajı
                QMessageBox.information(
                    self, 
                    "✅ Başarılı",
                    f"<b>'{tarif_adi}'</b> favorilerden çıkarıldı."
                )
                
            except Exception as e:
                QMessageBox.critical(
                    self,
                    "❌ Hata",
                    f"Favoriden çıkarılırken hata oluştu:\n{str(e)}"
                )
    
    def _tumunu_kaldir(self):
        """Tüm favorileri kaldır"""
        try:
            fav_sayisi = self.s.db.execute_query(
                "SELECT COUNT(*) as c FROM favoriler WHERE kullanici_id=?",
                (self.user.id,)
            )[0]['c']
        except:
            fav_sayisi = 0
        
        if fav_sayisi == 0:
            QMessageBox.information(
                self, 
                "ℹ️ Bilgi",
                "Favori listeniz zaten boş."
            )
            return
        
        # Onay mesajı
        reply = QMessageBox.warning(
            self, 
            "⚠️ Tümünü Kaldır",
            f"<b>{fav_sayisi}</b> favori tarifinizin tamamını kaldırmak istediğinize emin misiniz?\n\n"
            "<b style='color:red;'>⚠️ Bu işlem geri alınamaz!</b>",
            QMessageBox.Yes | QMessageBox.No, 
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                # Tüm favorileri sil
                self.s.db.execute_update(
                    "DELETE FROM favoriler WHERE kullanici_id=?",
                    (self.user.id,)
                )
                
                # Tüm tariflerin favori sayılarını güncelle
                self.s.db.execute_update("""
                    UPDATE tarifler 
                    SET favori_sayisi = (
                        SELECT COUNT(*) FROM favoriler WHERE tarif_id = tarifler.id
                    )
                """)
                
                # Sinyal gönder
                self.favori_silindi.emit()
                
                # Tabloyu yenile
                self.load()
                
                # Başarılı mesajı
                QMessageBox.information(
                    self, 
                    "✅ Başarılı",
                    "Tüm favorileriniz başarıyla kaldırıldı."
                )
                
            except Exception as e:
                QMessageBox.critical(
                    self,
                    "❌ Hata",
                    f"Favoriler kaldırılırken hata oluştu:\n{str(e)}"
                )