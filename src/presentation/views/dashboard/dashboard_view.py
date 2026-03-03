"""
Vista del Dashboard
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QScrollArea, QFrame, QGridLayout
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
import asyncio

from ....core.dependency_container import get_container
from ....core.logging import get_logger
from ....domain.interfaces.patient_repository import IPatientRepository
from ....domain.interfaces.historia_repository import IHistoriaRepository
from ....domain.interfaces.user_repository import IUserRepository
from ...styles.style_manager import get_style_manager
from ...components import StatCard, DataTable

logger = get_logger(__name__)


class DashboardView(QWidget):
    """Vista principal del dashboard"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self._patient_repo = get_container().resolve(IPatientRepository)
        self._historia_repo = get_container().resolve(IHistoriaRepository)
        self._user_repo = get_container().resolve(IUserRepository)
        
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("dashboard-view")
        
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(24)
        
        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        # Contenido
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(24)
        
        # Título de bienvenida
        self.welcome_label = QLabel("Bienvenido a MedCore")
        self.welcome_label.setObjectName("welcome")
        font = QFont("Segoe UI", 28)
        font.setBold(True)
        self.welcome_label.setFont(font)
        content_layout.addWidget(self.welcome_label)
        
        # Subtítulo
        self.subtitle_label = QLabel("Resumen del sistema")
        self.subtitle_label.setObjectName("subtitle")
        font = QFont("Segoe UI", 14)
        self.subtitle_label.setFont(font)
        content_layout.addWidget(self.subtitle_label)
        
        # Tarjetas de estadísticas
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(16)
        
        self.patients_card = StatCard(
            "Pacientes",
            "0",
            "👥",
            "Total de pacientes registrados"
        )
        stats_layout.addWidget(self.patients_card)
        
        self.histories_card = StatCard(
            "Consultas",
            "0",
            "📋",
            "Total de consultas realizadas"
        )
        stats_layout.addWidget(self.histories_card)
        
        self.users_card = StatCard(
            "Usuarios",
            "0",
            "👤",
            "Usuarios del sistema"
        )
        stats_layout.addWidget(self.users_card)
        
        self.today_card = StatCard(
            "Hoy",
            "0",
            "📅",
            "Consultas del día"
        )
        stats_layout.addWidget(self.today_card)
        
        content_layout.addLayout(stats_layout)
        
        # Sección de actividad reciente
        content_layout.addSpacing(16)
        
        recent_title = QLabel("Actividad Reciente")
        recent_title.setObjectName("section-title")
        font = QFont("Segoe UI", 18)
        font.setBold(True)
        recent_title.setFont(font)
        content_layout.addWidget(recent_title)
        
        # Tabla de actividad reciente
        self.recent_table = DataTable()
        self.recent_table.set_columns([
            {"key": "patient", "title": "Paciente", "width": "stretch"},
            {"key": "date", "title": "Fecha", "width": 120},
            {"key": "type", "title": "Tipo", "width": 150},
            {"key": "doctor", "title": "Médico", "width": 150},
        ])
        self.recent_table.setFixedHeight(300)
        content_layout.addWidget(self.recent_table)
        
        content_layout.addStretch()
        
        scroll.setWidget(content)
        layout.addWidget(scroll)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #dashboard-view {{
                background-color: {theme.background};
            }}
            #welcome {{
                color: {theme.text_primary};
                background: transparent;
            }}
            #subtitle {{
                color: {theme.text_secondary};
                background: transparent;
            }}
            #section-title {{
                color: {theme.text_primary};
                background: transparent;
            }}
        """)
    
    def load_data(self):
        """Carga los datos del dashboard"""
        try:
            # Ejecutar en async
            asyncio.run(self._load_data_async())
        except Exception as e:
            logger.error(f"Error cargando datos del dashboard: {e}")
    
    async def _load_data_async(self):
        """Carga datos de forma asíncrona"""
        try:
            # Contar pacientes
            patients_count = await self._patient_repo.count()
            self.patients_card.set_value(str(patients_count))
            
            # Contar historias
            # Nota: Necesitaríamos un método count() en el repo de historias
            # Por ahora usamos 0
            self.histories_card.set_value("0")
            
            # Contar usuarios
            users_count = await self._user_repo.count()
            self.users_card.set_value(str(users_count))
            
            # Consultas de hoy (simulado)
            self.today_card.set_value("0")
            
            # Cargar actividad reciente
            # Esto es simulado - en producción vendría de la BD
            self.recent_table.set_data([])
            
        except Exception as e:
            logger.error(f"Error en _load_data_async: {e}")
    
    def showEvent(self, event):
        """Al mostrar, recargar datos"""
        super().showEvent(event)
        self.load_data()
