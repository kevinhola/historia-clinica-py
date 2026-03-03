"""
Ventana principal de la aplicación
"""

from typing import Optional, Dict
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QStackedWidget, QLabel
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont

from ..core.config import get_config
from ..core.constants import UserRole
from ..core.dependency_container import get_container
from ..core.logging import get_logger
from ..domain.interfaces.auth_service import IAuthService
from .styles.style_manager import get_style_manager
from .components import Sidebar, Header
from .views.auth.login_view import LoginView
from .views.dashboard.dashboard_view import DashboardView
from .views.patients.patients_view import PatientsView
from .views.histories.histories_view import HistoriesView
from .views.users.users_view import UsersView

logger = get_logger(__name__)


class MainWindow(QMainWindow):
    """Ventana principal de la aplicación"""
    
    def __init__(self):
        super().__init__()
        
        self._current_user = None
        self._current_role = None
        
        self.setup_ui()
        self.setup_styles()
        self.show_login()
    
    def setup_ui(self):
        """Configura la UI principal"""
        config = get_config()
        
        # Configuración de la ventana
        self.setWindowTitle(config.APP_NAME)
        self.setMinimumSize(
            config.WINDOW_MIN_WIDTH,
            config.WINDOW_MIN_HEIGHT
        )
        self.resize(1400, 800)
        
        # Widget central
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # Layout principal
        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Stack para vistas (login vs app)
        self.stack = QStackedWidget()
        self.main_layout.addWidget(self.stack)
        
        # Vista de login
        self.login_view = LoginView()
        self.login_view.login_success.connect(self.on_login_success)
        self.stack.addWidget(self.login_view)
        
        # Vista principal de la app (después del login)
        self.app_widget = QWidget()
        self.app_layout = QHBoxLayout(self.app_widget)
        self.app_layout.setContentsMargins(0, 0, 0, 0)
        self.app_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.setVisible(False)  # Oculto inicialmente
        self.app_layout.addWidget(self.sidebar)
        
        # Contenido principal
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(0)
        
        # Header
        self.header = Header()
        self.header.logout_clicked.connect(self.on_logout)
        self.content_layout.addWidget(self.header)
        
        # Stack de vistas
        self.views_stack = QStackedWidget()
        self.content_layout.addWidget(self.views_stack)
        
        # Vistas
        self.dashboard_view = DashboardView()
        self.views_stack.addWidget(self.dashboard_view)
        
        self.patients_view = PatientsView()
        self.views_stack.addWidget(self.patients_view)
        
        self.histories_view = HistoriesView()
        self.views_stack.addWidget(self.histories_view)
        
        self.users_view = UsersView()
        self.views_stack.addWidget(self.users_view)
        
        self.app_layout.addWidget(self.content_widget)
        self.stack.addWidget(self.app_widget)
    
    def setup_styles(self):
        """Configura los estilos"""
        # Aplicar tema
        get_style_manager().apply_theme()
    
    def setup_sidebar(self):
        """Configura el sidebar según el rol"""
        self.sidebar.clear()  # Limpiar items existentes
        
        # Dashboard (todos)
        self.sidebar.add_item("📊", "Dashboard", lambda: self.show_view(0))
        
        # Pacientes (médicos y recepcionistas)
        if self._current_role in [UserRole.MEDICO.value, UserRole.RECEPCIONISTA.value, UserRole.ADMINISTRADOR.value]:
            self.sidebar.add_item("👥", "Pacientes", lambda: self.show_view(1))
        
        # Historias (solo médicos y admin)
        if self._current_role in [UserRole.MEDICO.value, UserRole.ADMINISTRADOR.value]:
            self.sidebar.add_item("📋", "Historias", lambda: self.show_view(2))
        
        # Usuarios (solo admin)
        if self._current_role == UserRole.ADMINISTRADOR.value:
            self.sidebar.add_item("👤", "Usuarios", lambda: self.show_view(3))
        
        self.sidebar.set_active_item(0)
    
    def show_login(self):
        """Muestra la vista de login"""
        self.stack.setCurrentIndex(0)
        self.sidebar.setVisible(False)
    
    def on_login_success(self, user_data: Dict):
        """Maneja login exitoso"""
        logger.info(f"Login exitoso: {user_data.get('email')}")
        
        self._current_user = user_data
        self._current_role = user_data.get('role')
        
        # Configurar header
        self.header.set_user_info(
            name=user_data.get('full_name', 'Usuario'),
            role=UserRole.get_display_name(self._current_role),
            initials=user_data.get('initials', 'U')
        )
        
        # Configurar sidebar
        self.setup_sidebar()
        self.sidebar.setVisible(True)
        
        # Mostrar app
        self.stack.setCurrentIndex(1)
        self.show_view(0)  # Dashboard
    
    def on_logout(self):
        """Maneja logout"""
        logger.info("Cerrando sesión")
        
        # Limpiar datos
        self._current_user = None
        self._current_role = None
        
        # Mostrar login
        self.show_login()
        
        # Limpiar formulario de login
        self.login_view.clear()
    
    def show_view(self, index: int):
        """Muestra una vista específica"""
        self.views_stack.setCurrentIndex(index)
        self.sidebar.set_active_item(index)
        
        # Actualizar título del header
        titles = {
            0: "Dashboard",
            1: "Pacientes",
            2: "Historias Clínicas",
            3: "Usuarios"
        }
        self.header.set_page_title(titles.get(index, "MedCore"))
    
    def closeEvent(self, event):
        """Maneja el cierre de la ventana"""
        # Cerrar sesión si está logueado
        if self._current_user:
            try:
                auth_service = get_container().resolve(IAuthService)
                import asyncio
                asyncio.run(auth_service.sign_out())
            except Exception as e:
                logger.error(f"Error al cerrar sesión: {e}")
        
        event.accept()
