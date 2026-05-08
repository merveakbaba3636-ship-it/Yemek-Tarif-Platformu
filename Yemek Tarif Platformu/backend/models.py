"""
Veri Modelleri - GourmetOS Ultimate
"""
from datetime import datetime, date
from typing import List, Dict, Any, Optional
import hashlib
import re
import json


class Malzeme:
    def __init__(self, ad: str, miktar: str, birim: str = "adet", malzeme_id: int = None):
        self.id = malzeme_id
        self.ad = ad.strip().title()
        self.miktar = miktar.strip()
        self.birim = birim.strip().lower() if birim else "adet"
    
    def to_dict(self):
        data = {"ad": self.ad, "miktar": self.miktar, "birim": self.birim}
        if self.id:
            data["id"] = self.id
        return data
    
    def __str__(self):
        return f"{self.ad} ({self.miktar} {self.birim})"


class Yorum:
    def __init__(self, yorum_id: int, tarif_id: int, kullanici_id: int, 
                 kullanici_ad: str, metin: str, puan: int = 5, tarih=None):
        self.id = yorum_id
        self.tarif_id = tarif_id
        self.kullanici_id = kullanici_id
        self.kullanici_ad = kullanici_ad
        self.metin = metin.strip()
        self.puan = max(1, min(5, puan))  # 1-5 arası
        self.tarih = tarih if tarih else date.today()
    
    def to_dict(self):
        return {
            "id": self.id,
            "tarif_id": self.tarif_id,
            "kullanici_id": self.kullanici_id,
            "kullanici_ad": self.kullanici_ad,
            "metin": self.metin,
            "puan": self.puan,
            "tarih": self.tarih.strftime("%d.%m.%Y") if hasattr(self.tarih, 'strftime') else str(self.tarih)
        }


class Tarif:
    def __init__(self, tarif_id: int, ad: str, kategori: str, 
                 hazirlama_suresi: int, pisirme_suresi: int = 0,
                 porsiyon: int = 4, zorluk: str = "Orta",
                 aciklama: str = "", yapilis: str = "", 
                 resim_url: str = "", kalori: int = 0,
                 ekleyen_id: int = 1, ekleyen_ad: str = "Admin"):
        self.id = tarif_id
        self.ad = ad.strip().title()
        self.kategori = kategori.strip().title()
        self.hazirlama_suresi = hazirlama_suresi
        self.pisirme_suresi = pisirme_suresi
        self.porsiyon = porsiyon
        self.zorluk = zorluk
        self.aciklama = aciklama.strip()
        self.yapilis = yapilis.strip()
        self.resim_url = resim_url
        self.kalori = kalori
        self.ekleyen_id = ekleyen_id
        self.ekleyen_ad = ekleyen_ad
        self.malzemeler: List[Malzeme] = []
        self.puanlar: List[int] = []
        self.yorumlar: List[Yorum] = []
        self.eklenme_tarihi = date.today()
        self.goruntulenme = 0
        self.favori_sayisi = 0
    
    def ortalama_puan(self):
        if not self.puanlar:
            return 0.0
        return round(sum(self.puanlar) / len(self.puanlar), 1)
    
    def toplam_sure(self):
        return self.hazirlama_suresi + self.pisirme_suresi
    
    def puan_dagilimi(self):
        """Yıldız dağılımını döndür"""
        dagilim = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        for p in self.puanlar:
            if p in dagilim:
                dagilim[p] += 1
        return dagilim
    
    def to_dict(self):
        return {
            "id": self.id,
            "ad": self.ad,
            "kategori": self.kategori,
            "hazirlama_suresi": self.hazirlama_suresi,
            "pisirme_suresi": self.pisirme_suresi,
            "toplam_sure": self.toplam_sure(),
            "porsiyon": self.porsiyon,
            "zorluk": self.zorluk,
            "aciklama": self.aciklama,
            "yapilis": self.yapilis,
            "kalori": self.kalori,
            "ekleyen_ad": self.ekleyen_ad,
            "malzemeler": [m.to_dict() for m in self.malzemeler],
            "ortalama_puan": self.ortalama_puan(),
            "puan_sayisi": len(self.puanlar),
            "puan_dagilimi": self.puan_dagilimi(),
            "yorum_sayisi": len(self.yorumlar),
            "goruntulenme": self.goruntulenme,
            "favori_sayisi": self.favori_sayisi,
            "eklenme_tarihi": self.eklenme_tarihi.strftime("%d.%m.%Y")
        }


class Kullanici:
    def __init__(self, kullanici_id: int, ad: str, email: str = "", 
                 sifre: str = "", rol: str = "kullanici",
                 profil_resmi: str = "", biyografi: str = "",
                 sifre_hash: str = ""):
        self.id = kullanici_id
        self.ad = ad.strip().title()
        self.email = email.strip().lower()
        
        # Var olan hash veya yeni şifreden hash
        if sifre_hash:
            self.sifre_hash = sifre_hash
        else:
            self.sifre_hash = hashlib.sha256(sifre.encode()).hexdigest() if sifre else ""
        
        self.rol = rol
        self.profil_resmi = profil_resmi
        self.biyografi = biyografi.strip() if biyografi else ""
        self.kayit_tarihi = date.today()
        self.favoriler: List[int] = []
        self.eklenen_tarifler: List[int] = []
    
    def sifre_dogrula(self, sifre: str) -> bool:
        """Şifre doğrulama - tüm kullanıcılar için"""
        if not self.sifre_hash:
            return True  # Şifresiz kullanıcı (eski sistem)
        return self.sifre_hash == hashlib.sha256(sifre.encode()).hexdigest()
    
    def sifre_degistir(self, eski_sifre: str, yeni_sifre: str) -> bool:
        """Şifre değiştir"""
        if not self.sifre_dogrula(eski_sifre):
            return False
        if len(yeni_sifre) < 4:
            return False
        self.sifre_hash = hashlib.sha256(yeni_sifre.encode()).hexdigest()
        return True
    
    def is_admin(self) -> bool:
        return self.rol == 'admin'
    
    def to_dict(self):
        return {
            "id": self.id,
            "ad": self.ad,
            "email": self.email,
            "rol": self.rol,
            "profil_resmi": self.profil_resmi,
            "biyografi": self.biyografi,
            "favori_sayisi": len(self.favoriler),
            "tarif_sayisi": len(self.eklenen_tarifler),
            "kayit_tarihi": self.kayit_tarihi.strftime("%d.%m.%Y")
        }