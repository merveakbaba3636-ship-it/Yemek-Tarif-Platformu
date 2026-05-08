from PyQt5.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QLabel,
                             QFrame,QTableWidget,QTableWidgetItem,QLineEdit,
                             QHeaderView,QAbstractItemView)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont
from gui.styles import Theme,Styles

class KPICard(QFrame):
    def __init__(self,t,v,i,c=None):
        super().__init__()
        co=c or Theme.DARK['accent']
        self.setStyleSheet(f"""
            QFrame{{
                background:{Theme.DARK['card']};
                border:2px solid {Theme.DARK['border']};
                border-left:5px solid {co};
                border-radius:14px;
                padding:16px 20px;
            }}
            QFrame:hover{{border-color:{co};}}
        """)
        self.setFixedHeight(95)
        self.setMinimumWidth(180)
        
        l=QHBoxLayout(self)
        l.setContentsMargins(16,12,16,12)
        l.setSpacing(12)
        
        icon=QLabel(i)
        icon.setStyleSheet("font-size:36px;background:transparent;")
        icon.setFixedWidth(50)
        icon.setAlignment(Qt.AlignCenter)
        l.addWidget(icon)
        
        vl=QVBoxLayout()
        vl.setSpacing(2)
        
        title=QLabel(t)
        title.setStyleSheet(f"color:{Theme.DARK['text_sub']};font-size:10px;font-weight:700;letter-spacing:1px;")
        title.setWordWrap(True)
        vl.addWidget(title)
        
        self.val=QLabel(str(v))
        self.val.setStyleSheet(f"color:{Theme.DARK['text']};font-size:26px;font-weight:800;")
        vl.addWidget(self.val)
        
        l.addLayout(vl)
        l.addStretch()

class DashboardPage(QWidget):
    def __init__(self,s):super().__init__();self.s=s;self.st=Styles();self.init();self.refresh()
    
    def init(self):
        l=QVBoxLayout(self);l.setContentsMargins(24,24,24,24);l.setSpacing(20)
        
        # KPI kartları - yatay scroll
        kpi=QHBoxLayout()
        kpi.setSpacing(12)
        
        self.k1=KPICard("TOPLAM TARİF","0","📖",Theme.DARK['info'])
        self.k2=KPICard("KULLANICI","0","👥",Theme.DARK['success'])
        self.k3=KPICard("YORUMLAR","0","💬",Theme.DARK['warning'])
        self.k4=KPICard("FAVORİ","0","💝",Theme.DARK['danger'])
        self.k5=KPICard("ORT. PUAN","0.0","⭐",Theme.DARK['accent'])
        
        for k in [self.k1,self.k2,self.k3,self.k4,self.k5]:
            kpi.addWidget(k)
        l.addLayout(kpi)
        
        # Arama
        bar=QHBoxLayout()
        t=QLabel("📋 Tüm Tarifler")
        t.setStyleSheet(f"color:{Theme.DARK['text']};font-size:18px;font-weight:800;")
        bar.addWidget(t)
        bar.addStretch()
        self.srch=QLineEdit()
        self.srch.setPlaceholderText("🔍 Tarif, kategori ara...")
        self.srch.setStyleSheet(self.st.search("320px"))
        self.srch.textChanged.connect(self._filter)
        bar.addWidget(self.srch)
        l.addLayout(bar)
        
        # Tablo
        self.tbl=QTableWidget()
        self.tbl.setColumnCount(7)
        self.tbl.setHorizontalHeaderLabels(["ID","TARİF ADI","KATEGORİ","ZORLUK","SÜRE","PUAN","MALZEME"])
        self.tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tbl.horizontalHeader().setSectionResizeMode(0,QHeaderView.Fixed)
        self.tbl.setColumnWidth(0,45)
        self.tbl.horizontalHeader().setSectionResizeMode(4,QHeaderView.Fixed)
        self.tbl.setColumnWidth(4,70)
        self.tbl.horizontalHeader().setSectionResizeMode(5,QHeaderView.Fixed)
        self.tbl.setColumnWidth(5,70)
        self.tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl.setAlternatingRowColors(True)
        self.tbl.verticalHeader().setVisible(False)
        self.tbl.setShowGrid(False)
        self.tbl.setStyleSheet(self.st.table)
        l.addWidget(self.tbl)
    
    def refresh(self):
        s=self.s.db.get_stats()
        self.k1.val.setText(str(s['tarif']))
        self.k2.val.setText(str(s['kullanici']))
        self.k3.val.setText(str(s['yorum']))
        self.k4.val.setText(str(s['favori']))
        self.k5.val.setText(f"{s['puan']:.1f}")
        
        tarifler=self.s.db.execute_query("""
            SELECT t.*,GROUP_CONCAT(m.ad||' ('||m.miktar||' '||m.birim||')',', ') as ml,
                   (SELECT AVG(puan) FROM puanlar WHERE tarif_id=t.id) as op
            FROM tarifler t LEFT JOIN malzemeler m ON t.id=m.tarif_id
            GROUP BY t.id ORDER BY t.ad""")
        
        self.tbl.setRowCount(len(tarifler))
        for r,t in enumerate(tarifler):
            items=[
                QTableWidgetItem(str(t['id'])),
                QTableWidgetItem(t['ad']),
                QTableWidgetItem(t['kategori']),
                QTableWidgetItem(t['zorluk']),
                QTableWidgetItem(f"{t['hazirlama_suresi']+t['pisirme_suresi']}dk"),
                QTableWidgetItem(f"⭐{t['op'] or 0:.1f}"),
                QTableWidgetItem(t['ml'] or "-")
            ]
            items[5].setForeground(QColor(Theme.DARK['warning']))
            for c,i in enumerate(items):
                i.setTextAlignment(Qt.AlignCenter)
                if c==6:i.setTextAlignment(Qt.AlignLeft|Qt.AlignVCenter)
                self.tbl.setItem(r,c,i)
    
    def _filter(self):
        a=self.srch.text().lower()
        for r in range(self.tbl.rowCount()):
            s=not a
            if a:
                for c in[1,2,6]:
                    i=self.tbl.item(r,c)
                    if i and a in i.text().lower():s=True;break
            self.tbl.setRowHidden(r,not s)