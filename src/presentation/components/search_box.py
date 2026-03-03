"""
Campo de búsqueda con icono
"""

from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QLineEdit, QPushButton, QFrame
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

from ..styles.style_manager import get_style_manager


class SearchBox(QFrame):
    """Campo de búsqueda con icono y botón de limpiar"""
    
    search_changed = Signal(str)  # Emite el texto de búsqueda
    search_submitted = Signal(str)  # Emite cuando se presiona Enter
    
    def __init__(self, placeholder: str = "Buscar...", parent=None):
        super().__init__(parent)
        
        self._placeholder = placeholder
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("search-box")
        self.setFixedHeight(44)
        
        # Layout
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 4, 0)
        layout.setSpacing(8)
        
        # Icono de búsqueda
        self.search_icon = QLabel("🔍")
        self.search_icon.setObjectName("icon")
        font = QFont("Segoe UI", 12)
        self.search_icon.setFont(font)
        layout.addWidget(self.search_icon)
        
        # Campo de texto
        self.input = QLineEdit()
        self.input.setPlaceholderText(self._placeholder)
        self.input.setFrame(False)
        self.input.textChanged.connect(self._on_text_changed)
        self.input.returnPressed.connect(self._on_return_pressed)
        layout.addWidget(self.input)
        
        # Botón de limpiar
        self.clear_btn = QPushButton("✕")
        self.clear_btn.setObjectName("clear-btn")
        self.clear_btn.setFixedSize(28, 28)
        self.clear_btn.setCursor(Qt.PointingHandCursor)
        self.clear_btn.clicked.connect(self.clear)
        self.clear_btn.setVisible(False)
        layout.addWidget(self.clear_btn)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #search-box {{
                background-color: {theme.input_bg};
                border: 1px solid {theme.input_border};
                border-radius: 8px;
            }}
            #search-box:focus-within {{
                border: 1px solid {theme.input_focus};
            }}
            #icon {{
                color: {theme.text_muted};
                background: transparent;
            }}
            QLineEdit {{
                background: transparent;
                border: none;
                color: {theme.text_primary};
                font-size: 14px;
            }}
            QLineEdit::placeholder {{
                color: {theme.text_muted};
            }}
            #clear-btn {{
                background-color: transparent;
                color: {theme.text_muted};
                border: none;
                border-radius: 4px;
                font-size: 12px;
            }}
            #clear-btn:hover {{
                background-color: {theme.surface_hover};
                color: {theme.text_primary};
            }}
        """)
    
    def _on_text_changed(self, text: str):
        """Maneja cambio de texto"""
        self.clear_btn.setVisible(bool(text))
        self.search_changed.emit(text)
    
    def _on_return_pressed(self):
        """Maneja Enter"""
        self.search_submitted.emit(self.input.text())
    
    def text(self) -> str:
        """Retorna el texto actual"""
        return self.input.text()
    
    def set_text(self, text: str):
        """Establece el texto"""
        self.input.setText(text)
    
    def clear(self):
        """Limpia el campo"""
        self.input.clear()
        self.search_changed.emit("")
    
    def set_focus(self):
        """Establece el foco"""
        self.input.setFocus()


class QLabel:
    pass  # Placeholder para evitar error


from PySide6.QtWidgets import QLabel  # noqa
