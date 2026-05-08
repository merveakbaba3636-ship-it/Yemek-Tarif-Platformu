from PyQt5.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,
                             QPushButton,QLineEdit,QSpinBox,QTableWidget,
                             QTableWidgetItem,QHeaderView,QAbstractItemView,
                             QFormLayout,QMessageBox,QComboBox,QTextEdit,QGroupBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from datetime import date
from gui.styles import Theme,Styles

class TarifEklePage(QWidget):
    def __init__(self,s,user):super().__init__();self.s=s;self.user=user;self.st=Styles();self._ui();self.load()
    
    def _ui(self):
        l=QHBoxLayout(self);l.setContentsMargins(30,30,30,30);l.setSpacing(20)
        
        # SOL FORM
        sol=QFrame();sol.setStyleSheet(self.st.card);sol.setFixedWidth(500)
        sl=QVBoxLayout(sol);sl.setContentsMargins(24,24,24,24);sl.setSpacing(12)
        sl.addWidget(QLabel("➕ Yeni Tarif Ekle"))
        
        f=QFormLayout();f.setSpacing(10)
        
        self.t_ad=QLineEdit();self.t_ad.setPlaceholderText("Tarif adı...");self.t_ad.setStyleSheet(self.st.input())
        f.addRow("📛 Ad:",self.t_ad)
        
        self.t_kat=QComboBox();self.t_kat.addItems(["Ana Yemek","Çorba","Tatlı","Salata","İçecek","Atıştırmalık","Kahvaltı","Diğer"])
        self.t_kat.setStyleSheet(self.st.input());f.addRow("📂 Kategori:",self.t_kat)
        
        self.t_haz=QSpinBox();self.t_haz.setRange(1,999);self.t_haz.setValue(20);self.t_haz.setStyleSheet(self.st.input())
        f.addRow("⏱️ Hazırlama (dk):",self.t_haz)
        
        self.t_pis=QSpinBox();self.t_pis.setRange(0,999);self.t_pis.setValue(15);self.t_pis.setStyleSheet(self.st.input())
        f.addRow("🔥 Pişirme (dk):",self.t_pis)
        
        self.t_por=QSpinBox();self.t_por.setRange(1,50);self.t_por.setValue(4);self.t_por.setStyleSheet(self.st.input())
        f.addRow("🍽️ Porsiyon:",self.t_por)
        
        self.t_zor=QComboBox();self.t_zor.addItems(["Kolay","Orta","Zor"]);self.t_zor.setStyleSheet(self.st.input())
        f.addRow("📊 Zorluk:",self.t_zor)
        
        self.t_kal=QSpinBox();self.t_kal.setRange(0,9999);self.t_kal.setValue(500);self.t_kal.setStyleSheet(self.st.input())
        f.addRow("🔥 Kalori:",self.t_kal)
        
        self.t_acik=QTextEdit();self.t_acik.setPlaceholderText("Kısa açıklama...");self.t_acik.setMaximumHeight(80)
        self.t_acik.setStyleSheet(self.st.input());f.addRow("📝 Açıklama:",self.t_acik)
        
        self.t_yap=QTextEdit();self.t_yap.setPlaceholderText("Yapılış adımları...");self.t_yap.setMaximumHeight(100)
        self.t_yap.setStyleSheet(self.st.input());f.addRow("📋 Yapılış:",self.t_yap)
        
        sl.addLayout(f)
        
        # MALZEME EKLEME
        mg=QGroupBox("🥘 Malzemeler");mg.setStyleSheet(self.st.group)
        mfl=QFormLayout()
        self.m_ad=QLineEdit();self.m_ad.setPlaceholderText("Malzeme");self.m_ad.setStyleSheet(self.st.input())
        mfl.addRow("Ad:",self.m_ad)
        
        mrow=QHBoxLayout()
        self.m_mik=QLineEdit();self.m_mik.setPlaceholderText("Miktar");self.m_mik.setStyleSheet(self.st.input())
        self.m_bir=QLineEdit();self.m_bir.setPlaceholderText("Birim");self.m_bir.setStyleSheet(self.st.input())
        mrow.addWidget(self.m_mik);mrow.addWidget(self.m_bir)
        mfl.addRow("Miktar:",mrow)
        
        mb=QPushButton("➕ Ekle");mb.setStyleSheet(self.st.btn_success());mb.clicked.connect(self._malzeme_ekle)
        mfl.addRow(mb);mg.setLayout(mfl);sl.addWidget(mg)
        
        # KAYDET
        kb=QPushButton("✅ Tarifi Kaydet");kb.setStyleSheet(self.st.btn_primary(True));kb.clicked.connect(self._kaydet)
        sl.addWidget(kb)
        
        l.addWidget(sol)
        
        # SAĞ TABLO
        sag=QFrame();sag.setStyleSheet(self.st.card)
        sgl=QVBoxLayout(sag);sgl.setContentsMargins(20,20,20,20)
        sgl.addWidget(QLabel("📋 Kayıtlı Tariflerim"))
        
        self.tbl=QTableWidget()
        self.tbl.setColumnCount(6)
        self.tbl.setHorizontalHeaderLabels(["ID","TARİF","KATEGORİ","ZORLUK","⏱️","⭐"])
        self.tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl.setAlternatingRowColors(True)
        self.tbl.verticalHeader().setVisible(False)
        self.tbl.setShowGrid(False)
        self.tbl.setStyleSheet(self.st.table)
        sgl.addWidget(self.tbl)
        
        l.addWidget(sag)
    
    def _malzeme_ekle(self):
        ad=self.m_ad.text().strip()
        if not ad:self._msg("Malzeme adı gerekli!","err");return
        self._msg(f"✅ {ad} eklendi (kaydettikten sonra)","ok")
        self.m_ad.clear();self.m_mik.clear();self.m_bir.clear()
    
    def _kaydet(self):
        ad=self.t_ad.text().strip()
        if not ad:self._msg("Tarif adı gerekli!","err");return
        
        mid=self.s.db.execute_query("SELECT MAX(id) as m FROM tarifler")[0]['m'] or 0
        tid=mid+1
        bugun=date.today().strftime('%Y-%m-%d')
        
        self.s.db.execute_update(
            "INSERT INTO tarifler(id,ad,kategori,hazirlama_suresi,pisirme_suresi,porsiyon,zorluk,aciklama,yapilis,kalori,ekleyen_id,ekleyen_ad,eklenme_tarihi) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (tid,ad,self.t_kat.currentText(),self.t_haz.value(),self.t_pis.value(),
             self.t_por.value(),self.t_zor.currentText(),self.t_acik.toPlainText(),
             self.t_yap.toPlainText(),self.t_kal.value(),self.user.id,self.user.ad,bugun))
        
        # Malzeme ekle
        if self.m_ad.text().strip():
            self.s.db.execute_update("INSERT INTO malzemeler(tarif_id,ad,miktar,birim) VALUES(?,?,?,?)",
                (tid,self.m_ad.text().strip(),self.m_mik.text() or "1",self.m_bir.text() or "adet"))
        
        self._msg(f"✅ '{ad}' kaydedildi! ID: {tid}","ok")
        self.load()
        self.t_ad.clear();self.t_acik.clear();self.t_yap.clear()
    
    def load(self):
        tarifler=self.s.db.execute_query("""
            SELECT t.*,(SELECT AVG(puan) FROM puanlar WHERE tarif_id=t.id) as op
            FROM tarifler t WHERE t.ekleyen_id=? ORDER BY t.id DESC""",(self.user.id,))
        self.tbl.setRowCount(len(tarifler))
        for r,t in enumerate(tarifler):
            items=[QTableWidgetItem(str(t['id'])),QTableWidgetItem(t['ad']),
                   QTableWidgetItem(t['kategori']),QTableWidgetItem(t['zorluk']),
                   QTableWidgetItem(f"{t['hazirlama_suresi']+t['pisirme_suresi']}dk"),
                   QTableWidgetItem(f"★ {t['op'] or 0:.1f}")]
            items[5].setForeground(QColor(Theme.DARK['warning']))
            for c,i in enumerate(items):i.setTextAlignment(Qt.AlignCenter);self.tbl.setItem(r,c,i)
    
    def _msg(self,m,t="ok"):
        msg=QMessageBox(self)
        msg.setWindowTitle({"ok":"✅","err":"❌","warn":"⚠️"}.get(t,""))
        msg.setText(m)
        if t=="ok":msg.setStyleSheet(self.st.notif_ok)
        elif t=="err":msg.setStyleSheet(self.st.notif_err)
        else:msg.setStyleSheet(self.st.notif_warn)
        msg.exec_()