"""
Gestor de estilos de la aplicación
"""

from typing import Optional
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QObject, Signal

from .theme import Theme, DarkTheme


class StyleManager(QObject):
    """
    Gestor de estilos de la aplicación.
    Maneja el tema actual y permite cambiarlo dinámicamente.
    """
    
    theme_changed = Signal()
    
    _instance: Optional['StyleManager'] = None
    _initialized: bool = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if StyleManager._initialized:
            return
        
        super().__init__()
        self._theme = DarkTheme()
        StyleManager._initialized = True
    
    @property
    def theme(self) -> Theme:
        """Obtiene el tema actual"""
        return self._theme
    
    def set_theme(self, theme: Theme) -> None:
        """Cambia el tema actual"""
        self._theme = theme
        self.apply_theme()
        self.theme_changed.emit()
    
    def apply_theme(self) -> None:
        """Aplica el tema actual a la aplicación"""
        app = QApplication.instance()
        if app:
            app.setStyleSheet(self._theme.get_stylesheet())
    
    def get_color(self, color_name: str) -> str:
        """Obtiene un color del tema actual"""
        return getattr(self._theme, color_name, "#FFFFFF")
    
    @classmethod
    def instance(cls) -> 'StyleManager':
        """Obtiene la instancia singleton"""
        return cls()


# Función helper
def get_style_manager() -> StyleManager:
    """Obtiene el gestor de estilos"""
    return StyleManager.instance()