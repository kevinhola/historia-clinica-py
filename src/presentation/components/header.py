"""
Header de la aplicación
"""

from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QFrame, QMenu
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

from ..styles.style_manager import get_style_manager


class Header(QFrame):
    """Header con información del usuario y acciones"""
    
    logout_clicked = Signal()
    profile_clicked = Signal()
    settings_clicked = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._user_name = "Usuario"
        self._user_role = ""
        self._user_initials = "U"
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI del header"""
        self.setFixedHeight(64)
        self.setObjectName("header")
        
        # Layout
        layout = QHBoxLayout(self)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(16)
        
        # Título de la página (izquierda)
        self.page_title = QLabel("Dashboard")
        self.page_title.setObjectName("page-title")
        font = QFont("Segoe UI", 18)
        font.setBold(True)
        self.page_title.setFont(font)
        layout.addWidget(self.page_title)
        
        layout.addStretch()
        
        # Información del usuario (derecha)
        self.user_container = QFrame()
        self.user_container.setObjectName("user-container")
        user_layout = QHBoxLayout(self.user_container)
        user_layout.setContentsMargins(12, 6, 12, 6)
        user_layout.setSpacing(12)
        
        # Avatar
        self.avatar = QLabel(self._user_initials)
        self.avatar.setObjectName("avatar")
        self.avatar.setFixedSize(40, 40)
        self.avatar.setAlignment(Qt.AlignCenter)
        font = QFont("Segoe UI", 14)
        font.setBold(True)
        self.avatar.setFont(font)
        user_layout.addWidget(self.avatar)
        
        # Info de usuario
        self.user_info = QWidget()
        info_layout = QVBoxLayout(self.user_info)
        info_layout.setContentsMargins(0, 0, 0, 0)
        info_layout.setSpacing(2)
        
        self.user_name_label = QLabel(self._user_name)
        self.user_name_label.setObjectName("user-name")
        font = QFont("Segoe UI", 13)
        font.setBold(True)
        self.user_name_label.setFont(font)
        info_layout.addWidget(self.user_name_label)
        
        self.user_role_label = QLabel(self._user_role)
        self.user_role_label.setObjectName("user-role")
        font = QFont("Segoe UI", 11)
        self.user_role_label.setFont(font)
        info_layout.addWidget(self.user_role_label)
        
        user_layout.addWidget(self.user_info)
        
        # Botón de menú
        self.menu_btn = QPushButton("▼")
        self.menu_btn.setFixedSize(32, 32)
        self.menu_btn.setCursor(Qt.PointingHandCursor)
        self.menu_btn.clicked.connect(self.show_user_menu)
        user_layout.addWidget(self.menu_btn)
        
        layout.addWidget(self.user_container)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #header {{
                background-color: {theme.surface};
                border-bottom: 1px solid {theme.border};
            }}
            #page-title {{
                color: {theme.text_primary};
                background: transparent;
            }}
            #user-container {{
                background-color: {theme.background};
                border-radius: 12px;
                border: 1px solid {theme.border};
            }}
            #avatar {{
                background-color: {theme.primary};
                color: {theme.text_on_primary};
                border-radius: 20px;
            }}
            #user-name {{
                color: {theme.text_primary};
                background: transparent;
            }}
            #user-role {{
                color: {theme.text_secondary};
                background: transparent;
            }}
            QPushButton {{
                background-color: transparent;
                color: {theme.text_secondary};
                border: none;
                border-radius: 6px;
                font-size: 10px;
            }}
            QPushButton:hover {{
                background-color: {theme.surface_hover};
                color: {theme.text_primary};
            }}
        """)
    
    def set_page_title(self, title: str):
        """Establece el título de la página"""
        self.page_title.setText(title)
    
    def set_user_info(self, name: str, role: str, initials: str):
        """Establece la información del usuario"""
        self._user_name = name
        self._user_role = role
        self._user_initials = initials
        
        self.user_name_label.setText(name)
        self.user_role_label.setText(role)
        self.avatar.setText(initials)
    
    def show_user_menu(self):
        """Muestra el menú de usuario"""
        menu = QMenu(self)
        menu.setStyleSheet(f"""
            QMenu {{
                background-color: {get_style_manager().theme.surface};
                border: 1px solid {get_style_manager().theme.border};
                border-radius: 8px;
                padding: 8px;
            }}
            QMenu::item {{
                padding: 10px 24px;
                border-radius: 6px;
                color: {get_style_manager().theme.text_primary};
            }}
            QMenu::item:selected {{
                background-color: {get_style_manager().theme.surface_hover};
            }}
        """)
        
        profile_action = menu.addAction("👤 Mi Perfil")
        profile_action.triggered.connect(self.profile_clicked.emit)
        
        settings_action = menu.addAction("⚙️ Configuración")
        settings_action.triggered.connect(self.settings_clicked.emit)
        
        menu.addSeparator()
        
        logout_action = menu.addAction("🚪 Cerrar Sesión")
        logout_action.triggered.connect(self.logout_clicked.emit)
        
        # Mostrar menú debajo del botón
        menu.exec(self.menu_btn.mapToGlobal(
            self.menu_btn.rect().bottomLeft()
        ))
