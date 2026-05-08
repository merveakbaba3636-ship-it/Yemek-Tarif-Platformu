from PyQt5.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,
                             QPushButton,QLineEdit,QSpinBox,QTableWidget,
                             QTableWidgetItem,QHeaderView,QAbstractItemView,
                             QMessageBox,QTextEdit,QScrollArea)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from datetime import date
from gui.styles import Theme,Styles

class TarifDetayPage(QWidget):
    def __init__(self,s,user):super().__init__();self.s=s;self.user=user;self.st=Styles();self._ui();self.load()
    
    def _ui(self):
        self.setStyleSheet("background:" + Theme.DARK['bg'] + ";")
        l=QHBoxLayout(self);l.setContentsMargins(20,20,20,20);l.setSpacing(16)
        
        # SOL - LİSTE
        sol=QFrame();sol.setStyleSheet(self.st.card);sol.setFixedWidth(380)
        sl=QVBoxLayout(sol);sl.setContentsMargins(16,16,16,16);sl.setSpacing(12)
        
        baslik=QLabel("📖 Tarif Listesi")
        baslik.setStyleSheet("color:" + Theme.DARK['text'] + ";font-size:16px;font-weight:800;")
        sl.addWidget(baslik)
        
        self.srch=QLineEdit();self.srch.setPlaceholderText("🔍 Ara...")
        self.srch.setStyleSheet(self.st.search("100%"))
        self.srch.textChanged.connect(self._filter);sl.addWidget(self.srch)
        
        self.tbl=QTableWidget()
        self.tbl.setColumnCount(3)
        self.tbl.setHorizontalHeaderLabels(["ID","TARİF","⭐"])
        self.tbl.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tbl.horizontalHeader().setSectionResizeMode(0,QHeaderView.Fixed)
        self.tbl.setColumnWidth(0,40)
        self.tbl.horizontalHeader().setSectionResizeMode(2,QHeaderView.Fixed)
        self.tbl.setColumnWidth(2,55)
        self.tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl.verticalHeader().setVisible(False);self.tbl.setShowGrid(False)
        self.tbl.setStyleSheet(self.st.table)
        self.tbl.clicked.connect(self._sec)
        sl.addWidget(self.tbl)
        
        l.addWidget(sol)
        
        # SAĞ - DETAY
        sag=QFrame();sag.setStyleSheet(self.st.card)
        sgl=QVBoxLayout(sag);sgl.setContentsMargins(20,20,20,20);sgl.setSpacing(14)
        
        self.d_baslik=QLabel("👆 Soldan bir tarif seçin")
        self.d_baslik.setStyleSheet("color:" + Theme.DARK['text'] + ";font-size:22px;font-weight:900;")
        self.d_baslik.setWordWrap(True)
        sgl.addWidget(self.d_baslik)
        
        # Bilgiler
        info=QFrame();info.setStyleSheet("background:" + Theme.DARK['card_hover'] + ";border-radius:10px;padding:12px;")
        il=QHBoxLayout(info);il.setSpacing(16)
        self.d_zor=QLabel();self.d_sure=QLabel();self.d_por=QLabel();self.d_kal=QLabel()
        for w in[self.d_zor,self.d_sure,self.d_por,self.d_kal]:
            w.setStyleSheet("color:" + Theme.DARK['text'] + ";font-size:13px;font-weight:600;")
            il.addWidget(w)
        sgl.addWidget(info)
        
        # Açıklama
        self.d_acik=QLabel();self.d_acik.setWordWrap(True)
        self.d_acik.setStyleSheet("color:" + Theme.DARK['text_secondary'] + ";font-size:13px;")
        sgl.addWidget(self.d_acik)
        
        # Malzemeler
        mf=QFrame();mf.setStyleSheet("background:" + Theme.DARK['card_hover'] + ";border-radius:10px;padding:12px;")
        ml=QVBoxLayout(mf);ml.setSpacing(6)
        mt=QLabel("🥘 Malzemeler");mt.setStyleSheet("color:" + Theme.DARK['accent'] + ";font-size:14px;font-weight:700;")
        ml.addWidget(mt)
        self.malz_list=QLabel();self.malz_list.setWordWrap(True)
        self.malz_list.setStyleSheet("color:" + Theme.DARK['text_secondary'] + ";font-size:12px;")
        ml.addWidget(self.malz_list)
        sgl.addWidget(mf)
        
        # Yapılış
        yf=QFrame();yf.setStyleSheet("background:" + Theme.DARK['card_hover'] + ";border-radius:10px;padding:12px;")
        yl=QVBoxLayout(yf);yl.setSpacing(6)
        yt=QLabel("📋 Yapılış");yt.setStyleSheet("color:" + Theme.DARK['accent'] + ";font-size:14px;font-weight:700;")
        yl.addWidget(yt)
        self.yap_text=QLabel();self.yap_text.setWordWrap(True)
        self.yap_text.setStyleSheet("color:" + Theme.DARK['text_secondary'] + ";font-size:12px;")
        yl.addWidget(self.yap_text)
        sgl.addWidget(yf)
        
        # Puan
        pf=QFrame();pf.setStyleSheet("background:" + Theme.DARK['card_hover'] + ";border-radius:10px;padding:10px;")
        pl=QHBoxLayout(pf);pl.setSpacing(10)
        pl.addWidget(QLabel("⭐ Puan:"))
        self.puan_val=QSpinBox();self.puan_val.setRange(1,5);self.puan_val.setValue(5)
        self.puan_val.setStyleSheet(self.st.input());pl.addWidget(self.puan_val)
        pb=QPushButton("Puan Ver");pb.setStyleSheet(self.st.btn_primary());pb.clicked.connect(self._puan_ver)
        pl.addWidget(pb);pl.addStretch()
        sgl.addWidget(pf)
        
        # Yorum
        yrm=QFrame();yrm.setStyleSheet("background:" + Theme.DARK['card_hover'] + ";border-radius:10px;padding:10px;")
        yrl=QVBoxLayout(yrm);yrl.setSpacing(8)
        yrl.addWidget(QLabel("💬 Yorum Yap"))
        self.yorum_input=QTextEdit();self.yorum_input.setMaximumHeight(60)
        self.yorum_input.setPlaceholderText("Yorumunuz...")
        self.yorum_input.setStyleSheet(self.st.input());yrl.addWidget(self.yorum_input)
        yb=QPushButton("Gönder");yb.setStyleSheet(self.st.btn_success());yb.clicked.connect(self._yorum_yap)
        yrl.addWidget(yb)
        sgl.addWidget(yrm)
        
        # Yorumlar
        self.yorum_list=QLabel();self.yorum_list.setWordWrap(True)
        self.yorum_list.setStyleSheet("color:" + Theme.DARK['text_secondary'] + ";font-size:11px;")
        sgl.addWidget(self.yorum_list)
        
        # Favori
        self.fav_btn=QPushButton("❤️ Favorilere Ekle");self.fav_btn.setStyleSheet(self.st.btn_outline())
        self.fav_btn.clicked.connect(self._favori)
        sgl.addWidget(self.fav_btn)
        
        sgl.addStretch()
        l.addWidget(sag)
        self.secili_id=None
    
    def load(self):
        tarifler=self.s.db.execute_query("SELECT t.*,(SELECT AVG(puan) FROM puanlar WHERE tarif_id=t.id) as op FROM tarifler t ORDER BY t.ad")
        self.tum_tarifler=tarifler
        self.tbl.setRowCount(len(tarifler))
        for r,t in enumerate(tarifler):
            items=[QTableWidgetItem(str(t['id'])),QTableWidgetItem(t['ad']),QTableWidgetItem(f"★{t['op'] or 0:.1f}")]
            items[2].setForeground(QColor(Theme.DARK['warning']))
            for c,i in enumerate(items):i.setTextAlignment(Qt.AlignCenter);self.tbl.setItem(r,c,i)
    
    def _filter(self):
        a=self.srch.text().lower()
        for r in range(self.tbl.rowCount()):
            s=not a
            if a:
                i=self.tbl.item(r,1)
                if i and a in i.text().lower():s=True
            self.tbl.setRowHidden(r,not s)
    
    def _sec(self):
        r=self.tbl.currentRow()
        if r<0:return
        tid=int(self.tbl.item(r,0).text())
        self.secili_id=tid
        t=self.s.db.execute_query("SELECT * FROM tarifler WHERE id=?",(tid,))[0]
        malz=self.s.db.execute_query("SELECT * FROM malzemeler WHERE tarif_id=?",(tid,))
        yorumlar=self.s.db.execute_query("SELECT * FROM yorumlar WHERE tarif_id=? ORDER BY id DESC",(tid,))
        
        self.d_baslik.setText(t['ad'])
        self.d_zor.setText("📊 " + t['zorluk'])
        self.d_sure.setText("⏱️ " + str(t['hazirlama_suresi']+t['pisirme_suresi']) + "dk")
        self.d_por.setText("🍽️ " + str(t['porsiyon']) + " kişi")
        self.d_kal.setText("🔥 " + str(t['kalori']) + " kcal")
        self.d_acik.setText(t['aciklama'] or "")
        
        mlist="\n".join(["• " + m['ad'] + " - " + m['miktar'] + " " + m['birim'] for m in malz]) if malz else "—"
        self.malz_list.setText(mlist)
        self.yap_text.setText(t['yapilis'] or "—")
        
        ytxt=""
        for y in yorumlar[:10]:
            ytxt+="⭐" + str(y['puan']) + " | " + y['kullanici_ad'] + ": " + y['metin'] + "\n"
        self.yorum_list.setText(ytxt if ytxt else "Henüz yorum yok")
        
        fv=self.s.db.execute_query("SELECT id FROM favoriler WHERE kullanici_id=? AND tarif_id=?",(self.user.id,tid))
        self.fav_btn.setText("❤️ Favorilerden Çıkar" if fv else "❤️ Favorilere Ekle")
    
    def _puan_ver(self):
        if not self.secili_id:self._msg("Önce tarif seçin!","err");return
        tid=self.secili_id;uid=self.user.id;p=self.puan_val.value()
        b=date.today().strftime('%Y-%m-%d')
        onceki=self.s.db.execute_query("SELECT id FROM puanlar WHERE tarif_id=? AND kullanici_id=?",(tid,uid))
        if onceki:self.s.db.execute_update("UPDATE puanlar SET puan=?,tarih=? WHERE tarif_id=? AND kullanici_id=?",(p,b,tid,uid))
        else:self.s.db.execute_update("INSERT INTO puanlar(tarif_id,kullanici_id,puan,tarih) VALUES(?,?,?,?)",(tid,uid,p,b))
        self._msg("⭐ Puan verildi!","ok");self._sec()
    
    def _yorum_yap(self):
        if not self.secili_id:self._msg("Önce tarif seçin!","err");return
        m=self.yorum_input.toPlainText().strip()
        if not m:self._msg("Yorum yazın!","err");return
        self.s.db.execute_update("INSERT INTO yorumlar(tarif_id,kullanici_id,kullanici_ad,metin,puan,tarih) VALUES(?,?,?,?,?,?)",(self.secili_id,self.user.id,self.user.ad,m,5,date.today().strftime('%Y-%m-%d')))
        self._msg("💬 Yorum eklendi!","ok");self.yorum_input.clear();self._sec()
    
    def _favori(self):
        if not self.secili_id:self._msg("Önce tarif seçin!","err");return
        tid=self.secili_id;uid=self.user.id
        fv=self.s.db.execute_query("SELECT id FROM favoriler WHERE kullanici_id=? AND tarif_id=?",(uid,tid))
        if fv:self.s.db.execute_update("DELETE FROM favoriler WHERE kullanici_id=? AND tarif_id=?",(uid,tid))
        else:self.s.db.execute_update("INSERT INTO favoriler(kullanici_id,tarif_id) VALUES(?,?)",(uid,tid))
        self._msg("✅ Güncellendi!","ok");self._sec()
    
    def _msg(self,m,t="ok"):
        msg=QMessageBox(self);msg.setWindowTitle({"ok":"✅","err":"❌"}.get(t,""));msg.setText(m)
        if t=="ok":msg.setStyleSheet(self.st.notif_ok)
        else:msg.setStyleSheet(self.st.notif_err)
        msg.exec_()