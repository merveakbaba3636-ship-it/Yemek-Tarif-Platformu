"""
Modern UI - GourmetOS Ultimate - Koyu Pembe Tema
"""
from PyQt5.QtGui import QColor

class Theme:
    DARK = {
        "bg": "#1A0F1E",
        "sidebar": "#231427",
        "card": "#2D1A33",
        "card_hover": "#35213D",
        "border": "#3D2847",
        "accent": "#FF6B9D",
        "accent_hover": "#FF8DB5",
        "accent_light": "rgba(255,107,157,0.15)",
        "success": "#7BDF8C",
        "warning": "#FFB347",
        "danger": "#FF6B6B",
        "info": "#7EB8FF",
        "text": "#F5E6FF",
        "text_secondary": "#C4A9D9",
        "text_sub": "#8B6E9E",
        "input_bg": "#1A0F1E",
        "input_border": "#3D2847",
        "input_focus": "#FF6B9D",
    }

class Styles:
    def __init__(self): self.theme = Theme.DARK
    
    @property
    def card(self):
        return "QFrame#card{background:" + self.theme['card'] + ";border:1px solid " + self.theme['border'] + ";border-radius:12px;padding:20px;}"
    
    def btn_primary(self, full=False):
        w = "width:100%;" if full else ""
        return "QPushButton{background:" + self.theme['accent'] + ";color:#fff;border:none;border-radius:8px;padding:10px 20px;font-size:13px;font-weight:600;" + w + "}QPushButton:hover{background:" + self.theme['accent_hover'] + ";}"
    
    def btn_success(self, full=False):
        w = "width:100%;" if full else ""
        return "QPushButton{background:" + self.theme['success'] + ";color:#1A0F1E;border:none;border-radius:8px;padding:10px 20px;font-size:13px;font-weight:600;" + w + "}QPushButton:hover{background:#9FE8AE;}"
    
    def btn_danger(self, full=False):
        w = "width:100%;" if full else ""
        return "QPushButton{background:" + self.theme['danger'] + ";color:#fff;border:none;border-radius:8px;padding:10px 20px;font-size:13px;font-weight:600;" + w + "}QPushButton:hover{background:#FF8E8E;}"
    
    def btn_outline(self):
        return "QPushButton{background:transparent;color:" + self.theme['accent'] + ";border:2px solid " + self.theme['accent'] + ";border-radius:8px;padding:8px 16px;font-size:13px;font-weight:600;}QPushButton:hover{background:" + self.theme['accent_light'] + ";}"
    
    def input(self):
        return "QLineEdit,QSpinBox,QComboBox,QTextEdit{background:" + self.theme['input_bg'] + ";color:" + self.theme['text'] + ";border:1px solid " + self.theme['input_border'] + ";border-radius:8px;padding:10px 14px;font-size:14px;}QLineEdit:focus,QSpinBox:focus,QComboBox:focus,QTextEdit:focus{border-color:" + self.theme['accent'] + ";}QComboBox::drop-down{border:none;}QComboBox QAbstractItemView{background:" + self.theme['card'] + ";color:" + self.theme['text'] + ";border:1px solid " + self.theme['border'] + ";border-radius:6px;padding:6px;}"
    
    @property
    def table(self):
        return "QTableWidget{background:" + self.theme['card'] + ";color:" + self.theme['text'] + ";border:1px solid " + self.theme['border'] + ";border-radius:10px;gridline-color:" + self.theme['border'] + ";font-size:13px;alternate-background-color:" + self.theme['card_hover'] + ";}QTableWidget::item{padding:10px 14px;}QHeaderView::section{background:" + self.theme['sidebar'] + ";color:" + self.theme['accent'] + ";padding:12px 14px;border:none;border-bottom:2px solid " + self.theme['accent'] + ";font-size:11px;font-weight:700;}"
    
    @property
    def tabs(self):
        return "QTabWidget::pane{background:" + self.theme['card'] + ";border:1px solid " + self.theme['border'] + ";border-radius:10px;padding:16px;}QTabBar::tab{background:transparent;color:" + self.theme['text_secondary'] + ";border:none;padding:10px 20px;font-size:13px;font-weight:600;}QTabBar::tab:selected{color:" + self.theme['accent'] + ";border-bottom:3px solid " + self.theme['accent'] + ";}"
    
    @property
    def group(self):
        return "QGroupBox{background:" + self.theme['card'] + ";border:1px solid " + self.theme['border'] + ";border-radius:10px;margin-top:20px;padding:24px 16px 16px;font-size:13px;font-weight:700;color:" + self.theme['text'] + "}QGroupBox::title{subcontrol-origin:margin;left:16px;padding:0 8px;color:" + self.theme['accent'] + "}"
    
    def search(self, w="300px"):
        return "QLineEdit{background:" + self.theme['input_bg'] + ";color:" + self.theme['text'] + ";border:1px solid " + self.theme['input_border'] + ";border-radius:24px;padding:10px 18px;font-size:14px;width:" + w + ";}QLineEdit:focus{border-color:" + self.theme['accent'] + ";}"
    
    @property
    def notif_ok(self):
        return "QMessageBox{background:" + self.theme['card'] + "}QLabel{color:" + self.theme['text'] + "}QPushButton{background:" + self.theme['success'] + ";color:#1A0F1E;border:none;border-radius:6px;padding:8px 20px;font-weight:600}"
    
    @property
    def notif_err(self):
        return "QMessageBox{background:" + self.theme['card'] + "}QLabel{color:" + self.theme['text'] + "}QPushButton{background:" + self.theme['danger'] + ";color:#fff;border:none;border-radius:6px;padding:8px 20px;font-weight:600}"
    
    @property
    def notif_warn(self):
        return "QMessageBox{background:" + self.theme['card'] + "}QLabel{color:" + self.theme['text'] + "}QPushButton{background:" + self.theme['warning'] + ";color:#1A0F1E;border:none;border-radius:6px;padding:8px 20px;font-weight:600}"