"""
Vista de Historias Clínicas
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from ...styles.style_manager import get_style_manager
from ...components import DataTable, SearchBox


class HistoriesView(QWidget):
    """Vista de historias clínicas"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("histories-view")
        
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(24)
        
        # Header
        header = QHBoxLayout()
        
        # Título
        title = QLabel("Historias Clínicas")
        title.setObjectName("page-title")
        font = QFont("Segoe UI", 24)
        font.setBold(True)
        title.setFont(font)
        header.addWidget(title)
        
        header.addStretch()
        
        # Búsqueda
        self.search_box = SearchBox("Buscar historia...")
        self.search_box.setFixedWidth(300)
        header.addWidget(self.search_box)
        
        # Botón nuevo
        self.new_btn = QPushButton("+ Nueva Consulta")
        self.new_btn.setFixedHeight(44)
        self.new_btn.setCursor(Qt.PointingHandCursor)
        self.new_btn.clicked.connect(self.on_new_history)
        header.addWidget(self.new_btn)
        
        layout.addLayout(header)
        
        # Tabla de historias
        self.table = DataTable()
        self.table.set_columns([
            {"key": "date", "title": "Fecha", "width": 120},
            {"key": "patient", "title": "Paciente", "width": "stretch"},
            {"key": "type", "title": "Tipo", "width": 150},
            {"key": "diagnosis", "title": "Diagnóstico", "width": 200},
            {"key": "doctor", "title": "Médico", "width": 150},
        ])
        layout.addWidget(self.table)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #histories-view {{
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
    
    def on_new_history(self):
        """Abre diálogo para nueva historia"""
        QMessageBox.information(
            self,
            "Nueva Consulta",
            "Funcionalidad en desarrollo"
        )
