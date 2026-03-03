"""
Tarjeta de estadísticas
"""

from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from ..styles.style_manager import get_style_manager


class StatCard(QFrame):
    """Tarjeta de estadísticas para el dashboard"""
    
    def __init__(self, title: str, value: str, icon: str = "", 
                 subtitle: str = "", parent=None):
        super().__init__(parent)
        
        self._title = title
        self._value = value
        self._icon = icon
        self._subtitle = subtitle
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI de la tarjeta"""
        self.setObjectName("stat-card")
        self.setFixedHeight(140)
        
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(8)
        
        # Header con icono y título
        header = QHBoxLayout()
        header.setSpacing(12)
        
        if self._icon:
            self.icon_label = QLabel(self._icon)
            self.icon_label.setObjectName("icon")
            font = QFont("Segoe UI", 24)
            self.icon_label.setFont(font)
            header.addWidget(self.icon_label)
        
        self.title_label = QLabel(self._title)
        self.title_label.setObjectName("title")
        font = QFont("Segoe UI", 12)
        self.title_label.setFont(font)
        header.addWidget(self.title_label)
        header.addStretch()
        
        layout.addLayout(header)
        
        # Valor
        self.value_label = QLabel(self._value)
        self.value_label.setObjectName("value")
        font = QFont("Segoe UI", 32)
        font.setBold(True)
        self.value_label.setFont(font)
        layout.addWidget(self.value_label)
        
        # Subtítulo
        if self._subtitle:
            self.subtitle_label = QLabel(self._subtitle)
            self.subtitle_label.setObjectName("subtitle")
            font = QFont("Segoe UI", 11)
            self.subtitle_label.setFont(font)
            layout.addWidget(self.subtitle_label)
        
        layout.addStretch()
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #stat-card {{
                background-color: {theme.surface};
                border: 1px solid {theme.border};
                border-radius: 12px;
            }}
            #stat-card:hover {{
                border: 1px solid {theme.primary}40;
            }}
            #icon {{
                background: transparent;
            }}
            #title {{
                color: {theme.text_secondary};
                background: transparent;
            }}
            #value {{
                color: {theme.text_primary};
                background: transparent;
            }}
            #subtitle {{
                color: {theme.text_muted};
                background: transparent;
            }}
        """)
    
    def set_value(self, value: str):
        """Actualiza el valor"""
        self._value = value
        self.value_label.setText(value)
    
    def set_subtitle(self, subtitle: str):
        """Actualiza el subtítulo"""
        self._subtitle = subtitle
        if hasattr(self, 'subtitle_label'):
            self.subtitle_label.setText(subtitle)
