from PyQt5.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,
                             QLineEdit,QTextEdit,QPushButton,QMessageBox)
from PyQt5.QtCore import Qt
from gui.styles import Theme,Styles
import hashlib

class ProfilPage(QWidget):
    def __init__(self,s,user):super().__init__();self.s=s;self.user=user;self.st=Styles();self._ui();self.load()
    
    def _ui(self):
        l=QVBoxLayout(self);l.setContentsMargins(30,30,30,30);l.setSpacing(20)
        l.addWidget(QLabel("👤 Profilim"))
        
        f=QFrame();f.setStyleSheet(self.st.card);f.setFixedWidth(500)
        fl=QVBoxLayout(f);fl.setSpacing(15)
        
        self.p_ad=QLineEdit();self.p_ad.setPlaceholderText("Ad Soyad");self.p_ad.setStyleSheet(self.st.input())
        fl.addWidget(QLabel("Ad:"));fl.addWidget(self.p_ad)
        
        self.p_mail=QLineEdit();self.p_mail.setPlaceholderText("E-Mail");self.p_mail.setStyleSheet(self.st.input())
        fl.addWidget(QLabel("E-Mail:"));fl.addWidget(self.p_mail)
        
        self.p_bio=QTextEdit();self.p_bio.setPlaceholderText("Biyografi...");self.p_bio.setMaximumHeight(100);self.p_bio.setStyleSheet(self.st.input())
        fl.addWidget(QLabel("Biyografi:"));fl.addWidget(self.p_bio)
        
        self.p_sifre=QLineEdit();self.p_sifre.setPlaceholderText("Yeni şifre (boş bırakılırsa değişmez)")
        self.p_sifre.setEchoMode(QLineEdit.Password);self.p_sifre.setStyleSheet(self.st.input())
        fl.addWidget(QLabel("Şifre:"));fl.addWidget(self.p_sifre)
        
        kb=QPushButton("💾 Kaydet");kb.setStyleSheet(self.st.btn_primary());kb.clicked.connect(self._kaydet)
        fl.addWidget(kb)
        
        l.addWidget(f);l.addStretch()
    
    def load(self):
        self.p_ad.setText(self.user.ad)
        self.p_mail.setText(self.user.email)
        self.p_bio.setText(self.user.biyografi)
    
    def _kaydet(self):
        ad=self.p_ad.text().strip();mail=self.p_mail.text().strip()
        bio=self.p_bio.toPlainText();sifre=self.p_sifre.text()
        
        if sifre:
            h=hashlib.sha256(sifre.encode()).hexdigest()
            self.s.db.execute_update("UPDATE kullanicilar SET ad=?,email=?,biyografi=?,sifre_hash=? WHERE id=?",(ad,mail,bio,h,self.user.id))
        else:
            self.s.db.execute_update("UPDATE kullanicilar SET ad=?,email=?,biyografi=? WHERE id=?",(ad,mail,bio,self.user.id))
        
        self.user.ad=ad;self.user.email=mail;self.user.biyografi=bio
        
        msg=QMessageBox(self);msg.setWindowTitle("✅");msg.setText("Profil güncellendi!")
        msg.setStyleSheet(self.st.notif_ok);msg.exec_()