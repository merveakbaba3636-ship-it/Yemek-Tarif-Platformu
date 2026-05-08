"""
SQLite Veritabanı - GourmetOS Ultimate
"""
import sqlite3
import os
import logging
from typing import List, Dict, Any, Tuple, Optional
from datetime import date
from contextlib import contextmanager
from threading import Lock

def setup_logging():
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename='logs/gourmetos.log', 
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

class DatabaseManager:
    def __init__(self, db_path: str = "data/gourmetos.db"):
        self.db_path = db_path
        self._lock = Lock()
        self._ensure_dirs()
        self._init_db()
        self._migrate_db()
        setup_logging()
        logging.info("✅ Veritabanı başlatıldı")
    
    def _ensure_dirs(self):
        for d in ["data", "logs", "exports", "backups"]:
            os.makedirs(d, exist_ok=True)
    
    @contextmanager
    def get_connection(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            logging.error(f"Veritabanı hatası: {e}")
            raise
        finally:
            conn.close()
    
    def _init_db(self):
        with self.get_connection() as conn:
            c = conn.cursor()
            
            # Kullanıcılar tablosu
            c.execute('''CREATE TABLE IF NOT EXISTS kullanicilar (
                id INTEGER PRIMARY KEY, 
                ad TEXT NOT NULL, 
                email TEXT DEFAULT '',
                sifre_hash TEXT DEFAULT '', 
                rol TEXT DEFAULT 'kullanici',
                profil_resmi TEXT DEFAULT '', 
                biyografi TEXT DEFAULT '',
                kayit_tarihi TEXT NOT NULL)''')
            
            # Tarifler tablosu
            c.execute('''CREATE TABLE IF NOT EXISTS tarifler (
                id INTEGER PRIMARY KEY, 
                ad TEXT NOT NULL,
                kategori TEXT DEFAULT 'Genel', 
                hazirlama_suresi INTEGER DEFAULT 30,
                pisirme_suresi INTEGER DEFAULT 0, 
                porsiyon INTEGER DEFAULT 4,
                zorluk TEXT DEFAULT 'Orta', 
                aciklama TEXT DEFAULT '', 
                yapilis TEXT DEFAULT '', 
                resim_url TEXT DEFAULT '',
                kalori INTEGER DEFAULT 0, 
                ekleyen_id INTEGER DEFAULT 1,
                ekleyen_ad TEXT DEFAULT 'Admin', 
                goruntulenme INTEGER DEFAULT 0,
                favori_sayisi INTEGER DEFAULT 0, 
                eklenme_tarihi TEXT NOT NULL)''')
            
            # Malzemeler tablosu
            c.execute('''CREATE TABLE IF NOT EXISTS malzemeler (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                tarif_id INTEGER NOT NULL,
                ad TEXT NOT NULL, 
                miktar TEXT NOT NULL, 
                birim TEXT DEFAULT 'adet',
                FOREIGN KEY (tarif_id) REFERENCES tarifler(id) ON DELETE CASCADE)''')
            
            # Puanlar tablosu
            c.execute('''CREATE TABLE IF NOT EXISTS puanlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                tarif_id INTEGER NOT NULL,
                kullanici_id INTEGER NOT NULL, 
                puan INTEGER CHECK(puan BETWEEN 1 AND 5),
                tarih TEXT NOT NULL)''')
            
            # Yorumlar tablosu
            c.execute('''CREATE TABLE IF NOT EXISTS yorumlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                tarif_id INTEGER NOT NULL,
                kullanici_id INTEGER NOT NULL, 
                kullanici_ad TEXT NOT NULL,
                metin TEXT NOT NULL, 
                puan INTEGER DEFAULT 5, 
                tarih TEXT NOT NULL,
                FOREIGN KEY (tarif_id) REFERENCES tarifler(id) ON DELETE CASCADE)''')
            
            # Favoriler tablosu - eklenme_tarihi İLE
            c.execute('''CREATE TABLE IF NOT EXISTS favoriler (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                kullanici_id INTEGER NOT NULL,
                tarif_id INTEGER NOT NULL,
                eklenme_tarihi TEXT DEFAULT CURRENT_DATE,
                FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id) ON DELETE CASCADE,
                FOREIGN KEY (tarif_id) REFERENCES tarifler(id) ON DELETE CASCADE)''')
    
    def _migrate_db(self):
        """Eksik sütunları ve indeksleri ekle"""
        with self.get_connection() as conn:
            c = conn.cursor()
            
            # Kullanicilar tablosu migrasyonu
            c.execute("PRAGMA table_info(kullanicilar)")
            columns = [col[1] for col in c.fetchall()]
            
            kullanici_migrations = {
                'son_giris': "TEXT DEFAULT ''",
                'aktif': "INTEGER DEFAULT 1"
            }
            
            for col_name, col_def in kullanici_migrations.items():
                if col_name not in columns:
                    try:
                        c.execute(f"ALTER TABLE kullanicilar ADD COLUMN {col_name} {col_def}")
                        logging.info(f"✅ Migration: kullanicilar.{col_name} eklendi")
                    except Exception as e:
                        logging.warning(f"Migration hatası (kullanicilar.{col_name}): {e}")
            
            # Favoriler tablosu migrasyonu
            c.execute("PRAGMA table_info(favoriler)")
            favori_columns = [col[1] for col in c.fetchall()]
            
            if 'eklenme_tarihi' not in favori_columns:
                try:
                    c.execute("ALTER TABLE favoriler ADD COLUMN eklenme_tarihi TEXT DEFAULT CURRENT_DATE")
                    logging.info("✅ Migration: favoriler.eklenme_tarihi eklendi")
                except Exception as e:
                    logging.warning(f"Migration hatası (favoriler.eklenme_tarihi): {e}")
            
            # UNIQUE indeksleri
            indeksler = [
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_kullanici_ad ON kullanicilar(ad)",
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_kullanici_email ON kullanicilar(email)",
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_puan_unique ON puanlar(tarif_id, kullanici_id)",
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_favori_unique ON favoriler(kullanici_id, tarif_id)",
                "CREATE INDEX IF NOT EXISTS idx_tarif_kategori ON tarifler(kategori)",
                "CREATE INDEX IF NOT EXISTS idx_tarif_zorluk ON tarifler(zorluk)",
                "CREATE INDEX IF NOT EXISTS idx_tarif_ekleyen ON tarifler(ekleyen_id)",
                "CREATE INDEX IF NOT EXISTS idx_yorum_tarif ON yorumlar(tarif_id)",
                "CREATE INDEX IF NOT EXISTS idx_puan_tarif ON puanlar(tarif_id)",
                "CREATE INDEX IF NOT EXISTS idx_favori_kullanici ON favoriler(kullanici_id)",
            ]
            
            for idx in indeksler:
                try:
                    c.execute(idx)
                except Exception as e:
                    logging.warning(f"İndeks hatası: {e}")
            
            # Varsayılan admin şifresini güncelle
            try:
                c.execute("""
                    UPDATE kullanicilar 
                    SET sifre_hash = ? 
                    WHERE ad = 'Admin' AND (sifre_hash = '' OR sifre_hash IS NULL)
                """, ('8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918',))
            except:
                pass
            
            logging.info("✅ Migration tamamlandı")
    
    def execute_query(self, query: str, params: Tuple = ()) -> List[Dict]:
        with self._lock:
            with self.get_connection() as conn:
                c = conn.cursor()
                c.execute(query, params)
                return [dict(row) for row in c.fetchall()]
    
    def execute_update(self, query: str, params: Tuple = ()) -> int:
        with self._lock:
            with self.get_connection() as conn:
                c = conn.cursor()
                c.execute(query, params)
                return c.rowcount
    
    def execute_many(self, query: str, params_list: List[Tuple]) -> int:
        with self._lock:
            with self.get_connection() as conn:
                c = conn.cursor()
                c.executemany(query, params_list)
                return c.rowcount
    
    def get_stats(self) -> Dict[str, Any]:
        s = {}
        s['tarif'] = self.execute_query("SELECT COUNT(*) as c FROM tarifler")[0]['c']
        s['kullanici'] = self.execute_query("SELECT COUNT(*) as c FROM kullanicilar WHERE COALESCE(aktif,1)=1")[0]['c']
        s['yorum'] = self.execute_query("SELECT COUNT(*) as c FROM yorumlar")[0]['c']
        s['favori'] = self.execute_query("SELECT COUNT(*) as c FROM favoriler")[0]['c']
        s['puan'] = self.execute_query("SELECT COALESCE(AVG(puan),0) as a FROM puanlar")[0]['a']
        return s
    
    def get_kullanici_by_name(self, ad: str) -> Optional[Dict]:
        result = self.execute_query(
            "SELECT * FROM kullanicilar WHERE ad=? AND COALESCE(aktif,1)=1", 
            (ad.strip(),)
        )
        return result[0] if result else None
    
    def get_kullanici_by_id(self, kullanici_id: int) -> Optional[Dict]:
        result = self.execute_query(
            "SELECT * FROM kullanicilar WHERE id=? AND COALESCE(aktif,1)=1",
            (kullanici_id,)
        )
        return result[0] if result else None
    
    def get_tarif_by_id(self, tarif_id: int) -> Optional[Dict]:
        result = self.execute_query(
            "SELECT t.*, COALESCE(AVG(p.puan),0) as ortalama_puan "
            "FROM tarifler t LEFT JOIN puanlar p ON t.id=p.tarif_id "
            "WHERE t.id=? GROUP BY t.id",
            (tarif_id,)
        )
        return result[0] if result else None
    
    def search_tarifler(self, query: str) -> List[Dict]:
        q = f"%{query}%"
        return self.execute_query(
            "SELECT t.*, COALESCE(AVG(p.puan),0) as ortalama_puan "
            "FROM tarifler t LEFT JOIN puanlar p ON t.id=p.tarif_id "
            "WHERE t.ad LIKE ? OR t.kategori LIKE ? OR t.aciklama LIKE ? "
            "GROUP BY t.id ORDER BY t.ad",
            (q, q, q)
        )
    
    def backup_database(self):
        import shutil
        from datetime import datetime
        backup_dir = "backups"
        os.makedirs(backup_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{backup_dir}/gourmetos_backup_{timestamp}.db"
        shutil.copy2(self.db_path, backup_path)
        logging.info(f"✅ Veritabanı yedeklendi: {backup_path}")
        return backup_path