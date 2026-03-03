"""
Vista de Usuarios
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from ...styles.style_manager import get_style_manager
from ...components import DataTable, SearchBox


class UsersView(QWidget):
    """Vista de gestión de usuarios"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("users-view")
        
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(24)
        
        # Header
        header = QHBoxLayout()
        
        # Título
        title = QLabel("Usuarios")
        title.setObjectName("page-title")
        font = QFont("Segoe UI", 24)
        font.setBold(True)
        title.setFont(font)
        header.addWidget(title)
        
        header.addStretch()
        
        # Búsqueda
        self.search_box = SearchBox("Buscar usuario...")
        self.search_box.setFixedWidth(300)
        header.addWidget(self.search_box)
        
        # Botón nuevo
        self.new_btn = QPushButton("+ Nuevo Usuario")
        self.new_btn.setFixedHeight(44)
        self.new_btn.setCursor(Qt.PointingHandCursor)
        self.new_btn.clicked.connect(self.on_new_user)
        header.addWidget(self.new_btn)
        
        layout.addLayout(header)
        
        # Tabla de usuarios
        self.table = DataTable()
        self.table.set_columns([
            {"key": "full_name", "title": "Nombre", "width": "stretch"},
            {"key": "email", "title": "Email", "width": 250},
            {"key": "role_display", "title": "Rol", "width": 120},
            {"key": "is_active", "title": "Activo", "width": 80},
        ])
        layout.addWidget(self.table)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #users-view {{
                background-color: {theme.background};
            }}
            #page-title {{
                color: {theme.text_primary};
                background: transparent;
            }}
        """)
        
        self.new_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {theme.primary};
                color: {theme.text_on_primary};
                border: none;
                border-radius: 8px;
                padding: 0 20px;
                font-weight: bold;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {theme.primary_hover};
            }}
        """)
    
    def on_new_user(self):
        """Abre diálogo para nuevo usuario"""
        QMessageBox.information(
            self,
            "Nuevo Usuario",
            "Funcionalidad en desarrollo"
        )
