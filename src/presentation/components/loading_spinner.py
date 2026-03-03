"""
Indicador de carga animado
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, QTimer, QSize
from PySide6.QtGui import QMovie, QFont

from ..styles.style_manager import get_style_manager


class LoadingSpinner(QWidget):
    """Indicador de carga con animación"""
    
    def __init__(self, text: str = "Cargando...", parent=None):
        super().__init__(parent)
        
        self._text = text
        self._dots = 0
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("loading-spinner")
        
        # Layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)
        layout.setAlignment(Qt.AlignCenter)
        
        # Spinner (usamos texto animado como spinner)
        self.spinner_label = QLabel("◌")
        self.spinner_label.setObjectName("spinner")
        self.spinner_label.setAlignment(Qt.AlignCenter)
        font = QFont("Segoe UI", 48)
        self.spinner_label.setFont(font)
        layout.addWidget(self.spinner_label)
        
        # Texto
        self.text_label = QLabel(self._text)
        self.text_label.setObjectName("text")
        self.text_label.setAlignment(Qt.AlignCenter)
        font = QFont("Segoe UI", 14)
        self.text_label.setFont(font)
        layout.addWidget(self.text_label)
        
        # Timer para animación
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._animate)
        self._timer.setInterval(150)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #loading-spinner {{
                background-color: {theme.surface};
                border-radius: 12px;
            }}
            #spinner {{
                color: {theme.primary};
                background: transparent;
            }}
            #text {{
                color: {theme.text_secondary};
                background: transparent;
            }}
        """)
    
    def _animate(self):
        """Animación del spinner"""
        self._dots = (self._dots + 1) % 4
        dots_text = "." * self._dots
        self.text_label.setText(f"{self._text}{dots_text}")
        
        # Rotar el spinner
        chars = ["◌", "○", "◍", "◎", "◉", "◎", "◍", "○"]
        char_idx = (self._dots + int(self._timer.interval() / 150)) % len(chars)
        self.spinner_label.setText(chars[char_idx])
    
    def start(self):
        """Inicia la animación"""
        self.show()
        self._timer.start()
    
    def stop(self):
        """Detiene la animación"""
        self._timer.stop()
        self.hide()
    
    def set_text(self, text: str):
        """Cambia el texto"""
        self._text = text
        self.text_label.setText(text)


class LoadingOverlay(QWidget):
    """Overlay de carga para widgets"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setObjectName("loading-overlay")
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        
        # Layout
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        
        # Spinner
        self.spinner = LoadingSpinner("Cargando...")
        layout.addWidget(self.spinner)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #loading-overlay {{
                background-color: {theme.background}80;
                border-radius: 8px;
            }}
        """)
    
    def showEvent(self, event):
        """Al mostrar, iniciar animación"""
        super().showEvent(event)
        self.spinner.start()
    
    def hideEvent(self, event):
        """Al ocultar, detener animación"""
        super().hideEvent(event)
        self.spinner.stop()
    
    def resize_to_parent(self):
        """Ajusta tamaño al padre"""
        if self.parent():
            self.setGeometry(self.parent().rect())
