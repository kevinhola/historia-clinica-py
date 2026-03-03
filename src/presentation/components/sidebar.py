"""
Sidebar colapsable animado
"""

from typing import List, Callable, Optional
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
    QLabel, QFrame, QGraphicsDropShadowEffect, QApplication
)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize
from PySide6.QtGui import QIcon, QFont

from ...core.config import get_config
from ...core.constants import Colors
from ..styles.style_manager import get_style_manager


class SidebarItem(QPushButton):
    """Item individual del sidebar"""
    
    def __init__(self, icon_text: str, label: str, parent=None):
        super().__init__(parent)
        self._label_text = label
        self._icon_text = icon_text
        self._is_collapsed = False
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI del item"""
        self.setFixedHeight(48)
        self.setCursor(Qt.PointingHandCursor)
        
        # Layout
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 0, 16, 0)
        layout.setSpacing(12)
        
        # Icono (usamos texto como icono por simplicidad)
        self.icon_label = QLabel(self._icon_text)
        self.icon_label.setFixedWidth(24)
        self.icon_label.setAlignment(Qt.AlignCenter)
        font = QFont()
        font.setPointSize(14)
        self.icon_label.setFont(font)
        layout.addWidget(self.icon_label)
        
        # Texto
        self.text_label = QLabel(self._label_text)
        self.text_label.setObjectName("sidebar-text")
        layout.addWidget(self.text_label)
        
        layout.addStretch()
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            SidebarItem {{
                background-color: transparent;
                border: none;
                border-radius: 8px;
                color: {theme.sidebar_text};
                text-align: left;
            }}
            SidebarItem:hover {{
                background-color: {theme.sidebar_hover};
            }}
            SidebarItem:checked {{
                background-color: {theme.sidebar_active};
                color: {theme.primary};
            }}
            QLabel {{
                color: inherit;
                background: transparent;
            }}
        """)
    
    def set_collapsed(self, collapsed: bool):
        """Establece estado colapsado"""
        self._is_collapsed = collapsed
        self.text_label.setVisible(not collapsed)
    
    def set_active(self, active: bool):
        """Establece estado activo"""
        self.setChecked(active)


class Sidebar(QFrame):
    """Sidebar colapsable con animaciones"""
    
    item_clicked = None  # Señal personalizada
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._is_collapsed = False
        self._items: List[SidebarItem] = []
        self._active_index = 0
        self._width_expanded = get_config().SIDEBAR_WIDTH
        self._width_collapsed = get_config().SIDEBAR_COLLAPSED_WIDTH
        
        self.setup_ui()
        self.setup_animations()
    
    def setup_ui(self):
        """Configura la UI del sidebar"""
        self.setFixedWidth(self._width_expanded)
        self.setObjectName("sidebar")
        
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 20, 12, 20)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignTop)
        
        # Logo / Título
        self.logo_container = QWidget()
        logo_layout = QHBoxLayout(self.logo_container)
        logo_layout.setContentsMargins(4, 0, 0, 0)
        
        self.logo_icon = QLabel("🏥")
        self.logo_icon.setFont(QFont("Segoe UI", 20))
        logo_layout.addWidget(self.logo_icon)
        
        self.logo_text = QLabel("MedCore")
        self.logo_text.setObjectName("logo-text")
        font = QFont("Segoe UI", 16)
        font.setBold(True)
        self.logo_text.setFont(font)
        logo_layout.addWidget(self.logo_text)
        logo_layout.addStretch()
        
        layout.addWidget(self.logo_container)
        layout.addSpacing(24)
        
        # Items del menú
        self.menu_container = QWidget()
        self.menu_layout = QVBoxLayout(self.menu_container)
        self.menu_layout.setContentsMargins(0, 0, 0, 0)
        self.menu_layout.setSpacing(4)
        
        layout.addWidget(self.menu_container)
        layout.addStretch()
        
        # Botón de colapsar
        self.collapse_btn = QPushButton("◀")
        self.collapse_btn.setFixedHeight(40)
        self.collapse_btn.setCursor(Qt.PointingHandCursor)
        self.collapse_btn.clicked.connect(self.toggle_collapse)
        layout.addWidget(self.collapse_btn)
        
        # Estilos
        self.update_style()
        
        # Sombra
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(Colors.SURFACE)
        shadow.setOffset(2, 0)
        self.setGraphicsEffect(shadow)
    
    def setup_animations(self):
        """Configura las animaciones"""
        self._animation = QPropertyAnimation(self, b"minimumWidth")
        self._animation.setDuration(250)
        self._animation.setEasingCurve(QEasingCurve.InOutCubic)
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #sidebar {{
                background-color: {theme.sidebar_bg};
                border-right: 1px solid {theme.border};
            }}
            #logo-text {{
                color: {theme.primary};
                background: transparent;
            }}
            QPushButton {{
                background-color: {theme.surface_light};
                color: {theme.text_secondary};
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {theme.surface_hover};
                color: {theme.text_primary};
            }}
        """)
    
    def add_item(self, icon: str, label: str, callback: Callable) -> SidebarItem:
        """Agrega un item al sidebar"""
        item = SidebarItem(icon, label)
        item.clicked.connect(callback)
        self._items.append(item)
        self.menu_layout.addWidget(item)
        return item
    
    def set_active_item(self, index: int):
        """Establece el item activo"""
        self._active_index = index
        for i, item in enumerate(self._items):
            item.set_active(i == index)
    
    def toggle_collapse(self):
        """Alterna el estado colapsado"""
        self.set_collapsed(not self._is_collapsed)
    
    def set_collapsed(self, collapsed: bool):
        """Establece el estado colapsado con animación"""
        self._is_collapsed = collapsed
        
        # Animar ancho
        target_width = self._width_collapsed if collapsed else self._width_expanded
        self._animation.stop()
        self._animation.setStartValue(self.width())
        self._animation.setEndValue(target_width)
        self._animation.start()
        
        # Actualizar items
        for item in self._items:
            item.set_collapsed(collapsed)
        
        # Actualizar logo
        self.logo_text.setVisible(not collapsed)
        
        # Actualizar botón
        self.collapse_btn.setText("▶" if collapsed else "◀")
        
        # Ajustar máximo ancho también
        self.setMaximumWidth(target_width)
    
    def is_collapsed(self) -> bool:
        """Retorna si está colapsado"""
        return self._is_collapsed
    
    def clear(self):  # ← AGREGAR AQUÍ

      while self.menu_layout.count():
        item = self.menu_layout.takeAt(0)
        if item.widget():
            item.widget().deleteLater()
      self._items.clear()
      self._active_index = 0
