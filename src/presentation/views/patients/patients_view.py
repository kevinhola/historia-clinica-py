"""
Vista de Pacientes
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QFrame, QMessageBox,
    QDialog
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
import asyncio
from typing import List, Dict, Any

from ....core.dependency_container import get_container
from ....core.logging import get_logger
from ....domain.interfaces.patient_repository import IPatientRepository
from ....application.dto.patient_dto import PatientResponseDTO
from ...styles.style_manager import get_style_manager
from ...components import DataTable, SearchBox, LoadingSpinner

logger = get_logger(__name__)


class PatientsView(QWidget):
    """Vista de gestión de pacientes"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self._patient_repo = get_container().resolve(IPatientRepository)
        self._patients: List[PatientResponseDTO] = []
        
        self.setup_ui()
        self.load_patients()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("patients-view")
        
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(24)
        
        # Header
        header = QHBoxLayout()
        
        # Título
        title = QLabel("Pacientes")
        title.setObjectName("page-title")
        font = QFont("Segoe UI", 24)
        font.setBold(True)
        title.setFont(font)
        header.addWidget(title)
        
        header.addStretch()
        
        # Búsqueda
        self.search_box = SearchBox("Buscar paciente...")
        self.search_box.search_changed.connect(self.on_search)
        self.search_box.setFixedWidth(300)
        header.addWidget(self.search_box)
        
        # Botón nuevo
        self.new_btn = QPushButton("+ Nuevo Paciente")
        self.new_btn.setFixedHeight(44)
        self.new_btn.setCursor(Qt.PointingHandCursor)
        self.new_btn.clicked.connect(self.on_new_patient)
        header.addWidget(self.new_btn)
        
        layout.addLayout(header)
        
        # Tabla de pacientes
        self.table = DataTable()
        self.table.set_columns([
            {"key": "full_document", "title": "Documento", "width": 150},
            {"key": "full_name", "title": "Nombre", "width": "stretch"},
            {"key": "age_display", "title": "Edad", "width": 80},
            {"key": "phone", "title": "Teléfono", "width": 130},
            {"key": "email", "title": "Email", "width": 200},
        ])
        self.table.set_actions([
            {"icon": "👁", "tooltip": "Ver", "callback": self.on_view},
            {"icon": "✏️", "tooltip": "Editar", "callback": self.on_edit},
        ])
        layout.addWidget(self.table)
        
        # Loading
        self.spinner = LoadingSpinner("Cargando pacientes...")
        self.spinner.setVisible(False)
        layout.addWidget(self.spinner)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #patients-view {{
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
    
    def load_patients(self):
        """Carga la lista de pacientes"""
        try:
            self.spinner.start()
            self.table.setVisible(False)
            
            asyncio.run(self._load_patients_async())
            
        except Exception as e:
            logger.error(f"Error cargando pacientes: {e}")
            QMessageBox.critical(
                self,
                "Error",
                "No se pudieron cargar los pacientes"
            )
        finally:
            self.spinner.stop()
            self.table.setVisible(True)
    
    async def _load_patients_async(self):
        """Carga pacientes de forma asíncrona"""
        try:
            patients = await self._patient_repo.get_all(limit=100)
            self._patients = [PatientResponseDTO.from_entity(p) for p in patients]
            self.refresh_table()
        except Exception as e:
            logger.error(f"Error en _load_patients_async: {e}")
    
    def refresh_table(self):
        """Refresca la tabla con los datos actuales"""
        data = [p.__dict__ for p in self._patients]
        self.table.set_data(data)
    
    def on_search(self, text: str):
        """Maneja la búsqueda"""
        if not text:
            self.refresh_table()
            return
        
        # Filtrar localmente
        filtered = [
            p for p in self._patients
            if text.lower() in p.full_name.lower()
            or text.lower() in p.document_number.lower()
            or (p.email and text.lower() in p.email.lower())
        ]
        
        data = [p.__dict__ for p in filtered]
        self.table.set_data(data)
    
    def on_new_patient(self):
        """Abre diálogo para nuevo paciente"""
        # TODO: Implementar diálogo de nuevo paciente
        QMessageBox.information(
            self,
            "Nuevo Paciente",
            "Funcionalidad en desarrollo"
        )
    
    def on_view(self, patient_data: Dict[str, Any]):
        """Muestra detalles del paciente"""
        # TODO: Implementar vista de detalles
        QMessageBox.information(
            self,
            "Ver Paciente",
            f"Ver detalles de: {patient_data.get('full_name')}"
        )
    
    def on_edit(self, patient_data: Dict[str, Any]):
        """Abre diálogo para editar paciente"""
        # TODO: Implementar diálogo de edición
        QMessageBox.information(
            self,
            "Editar Paciente",
            f"Editar: {patient_data.get('full_name')}"
        )
    
    def showEvent(self, event):
        """Al mostrar, recargar datos"""
        super().showEvent(event)
        self.load_patients()
